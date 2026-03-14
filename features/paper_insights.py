import os
from openai import OpenAI

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.environ["HF_TOKEN"],
)

MODEL_NAME = "meta-llama/Llama-3.1-8B-Instruct"


def generate_paper_insight(text, insight_type):
    if not text or not text.strip():
        return "No text extracted from the PDF."

    text = text[:12000]

    prompts = {
        "simple": f"""
You are helping a student understand a research paper.

Explain the following paper in very simple language.
Avoid technical jargon where possible.
Make it easy for a beginner to understand.

Paper text:
{text}
""",
        "contributions": f"""
You are analyzing a research paper.

Extract the key contributions of the paper in bullet points.
Only mention contributions clearly supported by the paper text.

Paper text:
{text}
""",
        "methodology": f"""
You are analyzing a research paper.

Extract and explain the methodology used in the paper.
Present it clearly in bullet points or short paragraphs.

Paper text:
{text}
""",
        "limitations": f"""
You are analyzing a research paper.

Identify the limitations, weaknesses, or constraints of the paper.
If limitations are not clearly stated, infer only cautiously and say so.

Paper text:
{text}
""",
        "future_work": f"""
You are analyzing a research paper.

Extract the future work section or likely future directions suggested by the paper.
If future work is not explicitly stated, say that clearly.

Paper text:
{text}
"""
    }

    prompt = prompts.get(insight_type)

    if not prompt:
        return "Invalid insight type."

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=500
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error while generating insight: {str(e)}"