import json
from ..middleware import llmInjector
from langchain_core.prompts import PromptTemplate

def format_history(history):

    return "\n".join(
        [f"{m['role'].upper()}: {m['content']}" for m in history]
    )

def extract_intent(user_query : str,history):

    formatted_history = format_history(history[-6:])

    template = """
        You are an analytics intent extractor.

        Conversation history:
        {history}

         Current user request:
            {user_query}

        Understand references like:
                - that
                - it
                - previous result

        First classify intent:

        intent_type:
            - CHAT → normal conversation
            - ANALYTICS → database query

        If CHAT:
            return metric = null
            dimensions = []

        Return JSON ONLY.

        Fields:
            - intent_type (CHAT | ANALYTICS)
            - metric (string or null)
            - dimensions (array)
            - time_filter (string or null)
            - sort (string or null)
            - output_type (report | chart | table)

      
        """

    llm = llmInjector.llm

    prompt = PromptTemplate.from_template(template)
    chain = prompt | llm

    response = chain.invoke({
        "user_query": user_query,
        "history": formatted_history
    })

    content = response.content

    if isinstance(content, list):
        text = "".join(
            item.get("text", "") if isinstance(item, dict) else str(item)
            for item in content
        )
    else:
        text = content

    text = text.strip().replace("```json", "").replace("```", "")

    try:
        return json.loads(text)
    except Exception:
        return {
            "intent_type": "CHAT",
            "metric": None,
            "dimensions": [],
            "time_filter": None,
            "sort": None,
            "output_type": "table"
        }


