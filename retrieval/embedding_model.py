from sentence_transformers import SentenceTransformer

# Load embedding model once
model = SentenceTransformer("all-MiniLM-L6-v2")


def embed_texts(texts):
    """
    Convert list of texts into embeddings
    """
    return model.encode(texts, convert_to_tensor=True)


def embed_query(query):
    """
    Convert query into embedding
    """
    return model.encode(query, convert_to_tensor=True)