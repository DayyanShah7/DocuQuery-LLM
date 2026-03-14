import os
from openai import OpenAI

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.environ["HF_TOKEN"],
)

def ask_question_about_pdf(text, question):
    if not text or not text.strip():
        return "No text extracted from the PDF."

    if not question or not question.strip():
        return "Please enter a question."

    text = text[:12000]

    prompt = f"""
You are an AI assistant answering questions about a research paper.

Use only the paper content below to answer the question.
If the answer is not clearly available in the paper text, say:
" The answer is not clearly stated in the provided paper text."

Paper text:
{text}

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

        return response.choices[0].message.content

    except Exception as e:
        return f"Error while generating answer: {str(e)}"