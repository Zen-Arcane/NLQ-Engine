from ..rag.loader import load_schema
from ..rag.embedder import embed_documents
from ..rag.retriever import retrieve
from ..rag.vector_store import create_index
from ..middleware import llmInjector
from sqlalchemy import text
from decimal import Decimal
from fastapi.encoders import jsonable_encoder
import logging
import sqlglot
from sqlglot import exp
from fastapi import HTTPException
from ..rag.semantic_layer import detect_metrics, required_tables_from_metrics
from ..rag.schema_graph import expand_tables
from ..nlp.intent_extractor import extract_intent
from ..models.message import Message
from ..db.database import get_user_db
import json
from ..models.conversations import Conversation
from ..services.visualizationService import detect_output_format, auto_chart
from ..services.reportService import generate_excel, generate_pdf


schema_docs = load_schema()
documents = [doc["content"] for doc in schema_docs]
embeddings = embed_documents(documents)
index = create_index(embeddings)
logger = logging.getLogger(__name__)

allowed_tables = {
    "sales_transaction",
    "product",
    "sales_rep",
    "region",
    "dim_date",
    "customer",
    "product_category",
    "sales_channel"
}


def query_engine(query, db, history):

    FORBIDDEN_SQL_KEYWORDS = [
        "select ",
        "insert ",
        "update ",
        "delete ",
        "drop ",
        "alter ",
        "grant ",
        "revoke ",
        "truncate ",
        "create ",
        "begin",
        "commit",
        "rollback",
        "savepoint"
    ]

    query_lower = query.lower()

    if any(k in query_lower for k in FORBIDDEN_SQL_KEYWORDS):
        return "I am just an analytical assistant. I cannot execute raw SQL queries."

    retrieved_schema = []
    intent = llmInjector.classify_intent(query, history)

    if intent == "CHAT":
        return llmInjector.lightweight_chat(query, history)

    if intent == "EXPLANATION":
        return llmInjector.explain_last_result(query, history)

    retrieved_schema = retrieve(query, index, schema_docs)

    retrieved_tables = {
        doc["table_name"] for doc in retrieved_schema
    }

    metrics = detect_metrics(query)

    metric_tables = required_tables_from_metrics(metrics)

    all_tables = retrieved_tables.union(metric_tables)

    expanded_tables = expand_tables(
        all_tables,
        depth=1,
        allowed_tables=allowed_tables
    )

    retrieved_schema = [
        doc for doc in schema_docs
        if doc["table_name"] in expanded_tables
    ]

    sql_query = llmInjector.generate_sql(
        query,
        retrieved_schema,
        history
    )

    if sql_query.startswith("CHAT_RESPONSE:"):
        return sql_query.replace("CHAT_RESPONSE:", "").strip()

    if sql_query.strip().upper() == "INSUFFICIENT CONTEXT":
        raise HTTPException(
            status_code=400,
            detail="Insufficient schema context to answer this query"
        )

    try:

        parsed_all = sqlglot.parse(sql_query)

        if len(parsed_all) > 1:
            raise HTTPException(status_code=400, detail="Multiple statements not allowed")

        parsed = parsed_all[0]

    except sqlglot.errors.ParseError:
        raise HTTPException(status_code=400, detail="Invalid SQL generated")

    cte_names = set()

    for cte in parsed.find_all(exp.CTE):
        cte_names.add(cte.alias_or_name.lower())

    for table in parsed.find_all(exp.Table):

        table_name = table.name.lower()

        if table_name in cte_names:
            continue

        if table_name.startswith("pg_") or \
           table_name.startswith("information_schema") or \
           table_name not in allowed_tables:

            raise HTTPException(
                status_code=400,
                detail="I am just an analytical assistant. I cannot access this information."
            )

    sql_clean = sql_query.strip().lower()

    if not (sql_clean.startswith("select") or sql_clean.startswith("with")):
        raise Exception("Only SELECT queries allowed")

    for node in parsed.walk():
        if isinstance(node, (
            exp.Insert,
            exp.Update,
            exp.Delete,
            exp.Drop,
            exp.Alter,
            exp.Create,
            exp.Grant,
            exp.Revoke,
            exp.Merge
        )):
            raise HTTPException(
                status_code=400,
                detail="I am just an analytical assistant. I cannot perform this operation."
            )

    logger.info("Generated SQL: %s", sql_query)

    try:
        results = db.execute(text(sql_query))

    except Exception as e:

        print("DB ERROR:", str(e))

        db.rollback()

        fixed_sql = llmInjector.fix_sql_from_error(
            original_query=query,
            failed_sql=sql_query,
            db_error=str(e)
        )

        results = db.execute(text(fixed_sql))

    rows = results.mappings().all()

    SENSITIVE_COLUMNS = {
        "product_id",
        "customer_id",
        "transaction_id",
        "sales_rep_id",
        "region_id",
        "channel_id",
        "date_id"
    }

    clean_rows = []

    for row in rows:

        filtered_row = {}

        for k, v in row.items():

            if k.lower() in SENSITIVE_COLUMNS:
                continue

            filtered_row[k] = float(v) if isinstance(v, Decimal) else v

        clean_rows.append(filtered_row)

    # # -------------------------
    # # VISUALIZATION LOGIC FIXED
    # # -------------------------

    # output_format = detect_output_format(query)

    # if output_format == "excel":
    #     file = generate_excel(clean_rows)

    #     return {
    #         "format": "excel",
    #         "file": file
    #     }

    # if output_format == "pdf":
    #     file = generate_pdf(clean_rows)

    #     return {
    #         "format": "pdf",
    #         "file": file
    #     }

    # if output_format in ["auto", "visual", "graph"]:
    #     output_format = auto_chart(clean_rows)

    # if output_format in ["bar", "pie", "line", "hist", "scatter"]:

    #     from ..services.visualizationService import detect_axes

    #     x_axis, y_axis = detect_axes(clean_rows)

    #     if not x_axis or not y_axis:
    #         return {
    #             "format": "table",
    #             "data": clean_rows
    #         }

    #     return {
    #         "format": output_format,
    #         "x_axis": x_axis,
    #         "y_axis": y_axis,
    #         "data": clean_rows
    #     }

    # return {
    #     "format": "table",
    #     "data": clean_rows
    # }
    output_format = detect_output_format(query)

    if output_format == "excel":
        file = generate_excel(clean_rows)

        return {
            "format": "excel",
            "file": file
        }

    if output_format == "pdf":
        file = generate_pdf(clean_rows)

        return {
            "format": "pdf",
            "file": file
        }

    if output_format in ["auto", "visual", "graph"]:
        output_format = auto_chart(clean_rows)

    if output_format in ["bar", "pie", "line", "hist", "scatter"]:

        from ..services.visualizationService import detect_axes

        x_axis, y_axis = detect_axes(clean_rows, output_format)

        if not x_axis or not y_axis:
            return {
                "format": "table",
                "data": clean_rows
            }

        return {
            "format": output_format,
            "x_axis": x_axis,
            "y_axis": y_axis,
            "data": clean_rows
        }

    return {
        "format": "table",
        "data": clean_rows
    }
def save_message(db, conversation_id, role, content):

    if isinstance(content, (dict, list)):
        content = json.dumps(content)   

    if content is None:
        content = "No response generated."

    content = str(content)

    message = Message(
        conversation_id=conversation_id,
        role=role,
        content=content
    )

    db.add(message)
    db.commit()

# def chat_agent(user_input):
    
#     llm = llmInjector.llm

#     response = llm.invoke(
#         f"""
#         You are a helpful analytics assistant.

#         If user asks casual questions, reply normally.
#         Keep responses short and natural.

#         User:
#         {user_input}
#         """
#     )

#     content = response.content

#     if isinstance(content, list):
#         return "".join(
#             item.get("text", "") if isinstance(item, dict)
#             else str(item)
#             for item in content
#         )

#     return str(content)


def get_conversation_history(db, conversation_id, limit=10):

    messages = (
        db.query(Message)
        .filter(Message.conversation_id == conversation_id)
        .order_by(Message.created_at.desc())  # newest first
        .limit(limit)
        .all()
    )

    messages = list(reversed(messages))  # restore chronological order

    return [
        {"role": m.role, "content": m.content}
        for m in messages
    ]


# def handle_message(db, conversation_id, user_input,db_user):

#     save_message(db, conversation_id, "user", user_input)
#     history = get_conversation_history(db, conversation_id)

#     intent = extract_intent(user_input,history)

#     if intent["intent_type"] == "CHAT":
#         response = chat_agent(user_input)

#     else:
#         response = query_engine(user_input,db_user,intent)

#     save_message(db, conversation_id, "assistant", response)

#     return response


def update_conversation_title(db, conversation_id, user_input):
    conv = db.query(Conversation).filter(
        Conversation.id == conversation_id
    ).first()

    if conv and (conv.title == "New Chat" or not conv.title):
        conv.title = " ".join(user_input.split()[:6])
        db.commit()
        db.refresh(conv)

def handle_message(db, conversation_id, user_input, db_user):

    save_message(db, conversation_id, "user", user_input)
    update_conversation_title(db, conversation_id, user_input)

    history = get_conversation_history(db, conversation_id)

    try:
        response = query_engine(user_input, db_user, history)

    except Exception as e:
        import traceback
        print("LLM ERROR:", repr(e))
        traceback.print_exc()
        response = "An internal error occurred."

    save_message(db, conversation_id, "assistant", response)

    return response

