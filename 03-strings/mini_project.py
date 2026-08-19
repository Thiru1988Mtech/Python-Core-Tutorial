"""
Mini Project — Text/Data Cleaner

A reusable text-cleaning pipeline: this exact shape (lowercase, strip
punctuation/whitespace, normalize) is what you'll reach for later when
preprocessing documents for RAG chunking/embedding.
"""
import re

RAW_SAMPLES = [
    "   Hello,    World!!!   ",
    "PYTHON is   AWESOME -- really!!",
    "Contact us at: support@example.com or visit https://example.com",
    "Line1\nLine2\tTabbed\n\nExtra blank lines",
]


def clean_text(text: str, *, lowercase: bool = True, strip_urls: bool = True,
                strip_emails: bool = True) -> str:
    if strip_emails:
        text = re.sub(r"\S+@\S+\.\S+", "", text)
    if strip_urls:
        text = re.sub(r"https?://\S+", "", text)
    text = re.sub(r"[^\w\s]", " ", text)      # strip punctuation
    text = re.sub(r"\s+", " ", text).strip()   # collapse whitespace
    if lowercase:
        text = text.lower()
    return text


def word_frequency(text: str) -> dict:
    words = text.split()
    freq = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1
    return freq


if __name__ == "__main__":
    for raw in RAW_SAMPLES:
        cleaned = clean_text(raw)
        print(f"RAW    : {raw!r}")
        print(f"CLEANED: {cleaned!r}")
        print("-" * 50)

    combined = " ".join(clean_text(s) for s in RAW_SAMPLES)
    print("Word frequency:", word_frequency(combined))
