from retrieval.embedding_model import embed_query
from retrieval.vector_store import VectorStore


def retrieve_semantic_chunk(chunks, question):
    """
    Retrieve the most relevant chunk using embeddings.
    """
    if not chunks:
        return ""

    if not question or not question.strip():
        return chunks[0]

    vector_store = VectorStore(chunks)
    query_embedding = embed_query(question)
    best_chunk = vector_store.search(query_embedding)

    return best_chunk