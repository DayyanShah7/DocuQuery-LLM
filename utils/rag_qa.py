import os
from openai import OpenAI
from utils.chunker import chunk_text
from retrieval.semantic_retriever import retrieve_semantic_chunk

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.environ["HF_TOKEN"],
)

def ask_question_with_rag(chunks, question):
    if not text or not text.strip():
        return {
            "answer": "No text extracted from the PDF.",
            "context": ""
        }

    if not question or not question.strip():
        return {
            "answer": "Please enter a question.",
            "context": ""
        }


    best_chunk = retrieve_semantic_chunk(chunks, question)

    prompt = f"""
You are an AI assistant answering questions about a research paper.

Use only the context below to answer the question.
If the answer is not clearly available in the context, say:
"The answer is not clearly stated in the provided paper text."

Context:
{best_chunk}

Question:
{question}
"""

    try:
        response = client.chat.completions.create(
            model="meta-llama/Llama-3.1-8B-Instruct",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
            max_tokens=400
        )

        return {
            "answer": response.choices[0].message.content,
            "context": best_chunk
        }

    except Exception as e:
        return {
            "answer": f"Error while generating answer: {str(e)}",
            "context": best_chunk
        }