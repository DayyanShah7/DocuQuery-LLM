import re

def retrieve_relevant_chunk(chunks, question):
    """
    Simple keyword-based retrieval:
    scores each chunk based on how many question words appear in it.
    Returns the best matching chunk.
    """
    if not chunks:
        return ""

    if not question or not question.strip():
        return chunks[0]

    question_words = re.findall(r"\w+", question.lower())

    best_chunk = chunks[0]
    best_score = -1

    for chunk in chunks:
        chunk_lower = chunk.lower()
        score = sum(1 for word in question_words if word in chunk_lower)

        if score > best_score:
            best_score = score
            best_chunk = chunk

    return best_chunk