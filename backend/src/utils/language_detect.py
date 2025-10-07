from langdetect import detect
from typing import Optional

def detect_lang(text: str) -> Optional[str]:
    try:
        code = detect(text)
        if code.startswith("zh"):
            return "zh"
        elif code.startswith("en"):
            return "en"
        return code
    except Exception:
        return None
