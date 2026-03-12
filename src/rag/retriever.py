import numpy as np
import faiss

from .embedder import embed_query

def retrieve(query,index,schema_docs,k=5):
    
    query_embedding = embed_query(query)
    query_embedding = np.array(query_embedding).astype("float32")

    faiss.normalize_L2(query_embedding)

    D,I = index.search(np.array(query_embedding),k) # D - Similarity Scores , I - Index of matching vectors

    results = []

    for idx in I[0]:
        results.append(schema_docs[idx])

    print("Retrieved tables:")
    for idx in I[0]:
        print(schema_docs[idx]["table_name"])


    return results