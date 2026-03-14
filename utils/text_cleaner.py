import re

def clean_extracted_text(text):
    if not text or not text.strip():
        return ""

    # Remove hyphenation across line breaks
    text = re.sub(r'-\s*\n\s*', '', text)

    # Replace single line breaks with spaces
    text = re.sub(r'(?<!\n)\n(?!\n)', ' ', text)

    # Keep paragraph breaks
    text = re.sub(r'\n\s*\n', '\n\n', text)

    # Remove repeated spaces/tabs
    text = re.sub(r'[ \t]+', ' ', text)

    # Remove spaces before punctuation
    text = re.sub(r'\s+([.,;:!?])', r'\1', text)

    return text.strip()