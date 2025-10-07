from typing import Dict
from .zh_en_models import get_pipeline_for_lang

def analyze_sentiment(text: str, lang: str) -> Dict:
    # Use a lightweight pipeline loader (lazy) from HuggingFace if available.
    pipe = get_pipeline_for_lang(lang)
    if pipe is None:
        # fallback: neutral
        return {"label": "neutral", "score": 0.5}
    res = pipe(text[:512])[0]
    # Normalize labels to {positive, negative, neutral}
    label = res.get("label", "").lower()
    if "1 star" in label or "2 star" in label or "negative" in label:
        norm = "negative"
    elif "4 star" in label or "5 star" in label or "positive" in label:
        norm = "positive"
    elif "3 star" in label or "neutral" in label:
        norm = "neutral"
    else:
        norm = "neutral"
    return {"label": norm, "score": float(res.get("score", 0.5))}
