import json

def load_schema(path="src/rag/schemas_kb.json"):
    with open(path,"r") as f:
        return json.load(f)
