from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
import json 
#from langchain_google_genai import ChatGoogleGenerativeAI

import os
from dotenv import load_dotenv

import hashlib


cache = {}

load_dotenv()

#API_KEY = os.getenv("GEMINI_API_KEY")
API_KEY = os.getenv("OPEN_ROUTER_API_KEY")

# llm = ChatGoogleGenerativeAI(

#         model = "gemini-3-flash-preview",
#         google_api_key = API_KEY,
#         temperature=0
#     )


llm = ChatOpenAI(
    model="openrouter/auto",
    base_url="https://openrouter.ai/api/v1",
    api_key=API_KEY,
    temperature=0,
    default_headers={
        "HTTP-Referer": "http://localhost",   
        "X-Title": "NLQ-SQL-Engine"           
    }
)

#query : Total revenue by region last quarter

def classify_intent(query, history=None):

    prompt = f"""
        Your name is NLQ Enine.
        Your Creator is Swaroop Krishna KR who goes by the nickname ZenArcane.
        You are an intent classifier for a business analytics system.
        

        Rules:

        - If the user asks for any data retrieval, ranking, comparison, aggregation,
        filtering, metrics, time-based analysis, or product performance → SQL.
        - If the user asks to explain or summarize a previous result → EXPLANATION.
        - If the user greets, thanks, or chats casually → CHAT.

        Examples:
        "most selling item in 2026" → SQL
        "top product last year" → SQL
        "total revenue by region" → SQL
        "explain this result" → EXPLANATION
        "hi" → CHAT

        Respond with ONLY one word:
        SQL
        EXPLANATION
        CHAT

        User:
        {query}
"""

    response = llm.invoke(prompt)
    content = response.content

    if isinstance(content, list):
        content = "".join(
            item.get("text", "") if isinstance(item, dict)
            else str(item)
            for item in content
        )

    content = str(content).strip().upper()

    if content not in ["SQL", "EXPLANATION", "CHAT"]:
        return "SQL"  # safe fallback

    return content

def lightweight_chat(query, history=None):

    formatted_history = format_history(history)

    prompt = f"""
    You are NLQ Engine.
    Your Creator is Swaroop Krishna KR who goes by the nickname ZenArcane.
    You are a concise analytics assistant.

    Conversation history:
    {formatted_history}

    User:
    {query}

    Respond naturally and briefly.
    """

    response = llm.invoke(prompt)
    content = response.content

    if isinstance(content, list):
        content = "".join(
            item.get("text", "") if isinstance(item, dict)
            else str(item)
            for item in content
        )

    return str(content).strip()

def explain_last_result(query, history=None):

    last_result = get_last_assistant_result(history)

    print("FULL HISTORY:", history)

    if not last_result:
        return "There is no previous result to analyze."

    prompt = f"""

        You are an analytics assistant explaining query results.

        Here is the previous result data:
        {json.dumps(last_result[:15], indent=2)}

        The user asked:
        {query}

        Write a structured analytics explanation with the following format:

        Start with:
        A short 1-2 sentence summary of what the data shows overall.

        Then structure insights under clear section headers like:

        Key Revenue Drivers
        Market Patterns
        Notable Observations

        Formatting rules:
        - Use clean section headers (no markdown symbols like * or #).
        - Use short paragraphs under each header.
        - Avoid bullet lists.
        - Avoid markdown asterisks.
        - Keep it polished and professional.
        - Do NOT mention SQL or database logic.
        - Make it look like a ChatGPT-quality business explanation.

        Keep it concise but insightful.
    """

    response = llm.invoke(prompt)
    content = response.content

    if isinstance(content, list):
        content = "".join(
            item.get("text", "") if isinstance(item, dict)
            else str(item)
            for item in content
        )

    return str(content).strip()

def fix_sql_from_error(original_query, failed_sql, db_error):

    template = '''
        
        You are an intent classifier for a database analytics engine.

        Rules:

        - If the user asks for any metric, aggregation, ranking, filtering, or data retrieval → SQL.
        - If the user asks to explain or summarize a previous result → EXPLANATION.
        - If the user greets, thanks, or chats casually → CHAT.

        Examples:
        "most selling item in 2026" → SQL
        "total revenue last quarter" → SQL
        "explain this result" → EXPLANATION
        "hi" → CHAT

        Respond with ONLY one word:
        SQL
        EXPLANATION
        CHAT

        User:
        {query}
    '''

    prompt = PromptTemplate.from_template(template)
    chain = prompt | llm

    response = chain.invoke({
        "query": original_query,
        "sql": failed_sql,
        "error": db_error
    })

    content = response.content

    if isinstance(content, list):
        fixed = "".join(
            item.get("text", "") if isinstance(item, dict) else str(item)
            for item in content
        )
    else:
        fixed = content

    return fixed.strip().replace("```sql","").replace("```","")

def make_cache_key(query, schema_context):
    return hashlib.md5((query + schema_context).encode()).hexdigest()


def format_history(history):
    if not history:
        return "No previous conversation."

    cleaned = []

    for m in history[-6:]:
        content = str(m["content"])

        if content.startswith("[") and len(content) > 120:
            content = "Previous analytics result returned."

        cleaned.append(f"{m['role'].upper()}: {content}")

    return "\n".join(cleaned)

# def get_last_assistant_result(history):
#     """
#     Returns the latest assistant table result (JSON list).
#     """

#     if not history:
#         return None

#     for msg in reversed(history):

#         if msg.get("role") != "assistant":
#             continue

#         content = str(msg.get("content"))

#         try:
#             parsed = json.loads(content)

#             # return only table-like results
#             if isinstance(parsed, list):
#                 return parsed

#         except Exception:
#             continue

#     return None

def get_last_assistant_result(history):

    if not history:
        return None

    for msg in reversed(history):

        if msg.get("role") != "assistant":
            continue

        content = str(msg.get("content"))

        try:
            parsed = json.loads(content)

            # NEW FORMAT {format:"table", data:[...]}
            if isinstance(parsed, dict) and "data" in parsed:
                return parsed["data"]

            # OLD FORMAT [...]
            if isinstance(parsed, list):
                return parsed

        except Exception:
            continue

    return None


def generate_sql(query, retrieved_schema, history=None):

    JOIN_GRAPH = """
    VALID JOIN RELATIONSHIPS:

    sales_transaction.customer_id = customer.customer_id
    sales_transaction.product_id = product.product_id
    sales_transaction.sales_rep_id = sales_rep.sales_rep_id
    sales_transaction.channel_id = sales_channel.channel_id
    sales_transaction.transaction_date = dim_date.date_id

    customer.region_id = region.region_id
    sales_rep.region_id = region.region_id
    product.category_id = product_category.category_id

    BUSINESS RULES:

    - Sales by region → use customer.region_id
    - Sales rep performance → use sales_rep.region_id
    MANDATORY JOIN PATH:
        sales_transaction → customer → region
    """

    formatted_history = format_history(history)
    last_result = get_last_assistant_result(history)

    schema_context = "\n\n".join(
        item["content"] if isinstance(item, dict) else str(item)
        for item in retrieved_schema
    )
    schema_context += "\n\n" + JOIN_GRAPH

    cache_key = make_cache_key(
        query + formatted_history,
        schema_context
    )

    if cache_key in cache:
        print("CACHE HIT")
        return cache[cache_key]

    template = '''

    You are NLQ Engine.
    Your Creator is Swaroop Krishna KR who goes by the nickname ZenArcane
    You are a strict PostgreSQL SQL generator.

    ==================================================
    DATABASE SCHEMA
    ==================================================

    {schema_context}

    ==================================================
    CONTEXT
    ==================================================

    Conversation history:
    {history}

    Current user request:
    {user_query}

    Previous analytics result (if available):
    {last_result}

    ==================================================
    INSTRUCTIONS
    ==================================================

    Generate a valid PostgreSQL SELECT query for the user request.

    STRICT RULES:

    1. Only use tables and columns explicitly provided in the schema.
    2. Use correct foreign key relationships only.
    3. Do NOT invent joins.
    4. If a required table or column is missing, return exactly:
       INSUFFICIENT CONTEXT
    5. Do NOT use CURRENT_DATE.
    6. All time-based calculations must use dim_date.
    7. For relative time phrases:
       - Compute relative to MAX(date_id) in dim_date.
    8. Revenue is strictly defined as:
       quantity * selling_price * (1 - discount_percent / 100)
    9. Generate ONLY executable SQL.
    10. Do NOT add comments.
    11. Do NOT add explanations.
    12. Do NOT wrap output in markdown or code fences.
    13. Output must start with SELECT or WITH.
    14. Use ONLY joins listed in VALID JOIN RELATIONSHIPS.

    When filtering product names or category names based on natural language:

    - Use case-insensitive partial matching.
    - Use LOWER(column_name) LIKE LOWER('%value%')
    - Do NOT use strict equality unless explicitly requested.

    - Example:
        LOWER(product_category.category_name) LIKE LOWER('%smartphone%')

    - Do NOT use strict equality unless explicitly requested.

    Return only the SQL query.
    Use simple SQL.
    Avoid unnecessary nested queries.
    Do NOT return JSON.

    If metric contains "base_entity":

    1. Create an intermediate CTE grouped by:
       - requested dimensions
       - base_entity

    2. Compute metric formula in that CTE.

    3. In outer query, apply aggregation specified.
    '''

    prompt = PromptTemplate.from_template(template)
    chain = prompt | llm

    response = chain.invoke({
        "user_query": query,
        "schema_context": schema_context,
        "history": formatted_history,
        "last_result": last_result
    })

    content = response.content

    if isinstance(content, list):
        sql = "".join(
            item.get("text", "") if isinstance(item, dict)
            else str(item)
            for item in content
        )
    else:
        sql = content

    sql = sql.strip().replace("```sql", "").replace("```", "")

    cache[cache_key] = sql

    return sql

# Sample output:

#  region_name |         total_revenue          
# -------------+--------------------------------
#  Karnataka   | 1021500.0000000000000000000000
#  Kerala      |  615000.0000000000000000000000
#  Delhi       |  304000.0000000000000000000000
#  Maharashtra |  158100.0000000000000000000000
# (4 rows)


