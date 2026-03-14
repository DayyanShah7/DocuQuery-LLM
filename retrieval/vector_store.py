import torch
from retrieval.embedding_model import embed_texts


class VectorStore:

    def __init__(self, chunks):
        self.chunks = chunks
        self.embeddings = embed_texts(chunks)

    def search(self, query_embedding):
        similarities = torch.cosine_similarity(
            query_embedding.unsqueeze(0),
            self.embeddings
        )

        best_index = similarities.argmax().item()

        return self.chunks[best_index]