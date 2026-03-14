import os
from openai import OpenAI

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.environ["HF_TOKEN"],
)

def summarize_with_llm(text):
    if not text or not text.strip():
        return "No text extracted from PDF."

    text = text[:12000]

    prompt = f"""
Summarize the following research paper.

Give:
- Main Idea
- Key Contributions
- Methodology
- Conclusion

Paper text:
{text}
"""

    try:
        response = client.chat.completions.create(
            model="meta-llama/Llama-3.1-8B-Instruct",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=400
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error while generating summary: {str(e)}"