import re
from typing import Optional

def basic_clean(text: str, lang: Optional[str] = None) -> str:
    if not text:
        return ""
    # remove urls
    text = re.sub(r"http[s]?://\S+", "", text)
    # remove html tags
    text = re.sub(r"<[^>]+>", " ", text)
    # collapse spaces
    text = re.sub(r"\s+", " ", text).strip()
    # simple ZH-specific trimming (placeholder)
    if lang == "zh":
        # Example: remove full-width spaces
        text = text.replace("\u3000", " ").strip()
    return text
