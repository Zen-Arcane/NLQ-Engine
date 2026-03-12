# Author : ZenArcane

# Used for storing Embeddings in Vector Store , FAISS vector store is used here.
# FAISS - Facebook AI Similarity Search.



import faiss
import numpy as np


def create_index(embeddings):

    embeddings = np.array(embeddings).astype("float32")
    dimension = embeddings.shape[1]
    faiss.normalize_L2(embeddings) #converts each vector to unit length.

    index = faiss.IndexFlatIP(dimension) #Index --> datastructure tha stores vectors 
                                         #   and allows similarity serach.
                                         # Flat --> Bruteforce search , IP = Inner Product.
    index.add(embeddings)

    return index
