def summarize_text(text):
    if not text or text.strip() == "":
        return "No text was extracted from the PDF."

    # Temporary simple summary:
    # take the first 1000 characters as a rough preview
    summary = text[:1000]

    if len(text) > 1000:
        summary += "..."

    return summary