from typing import Optional
try:
    from transformers import pipeline
except Exception:
    pipeline = None

_zh_pipe = None
_en_pipe = None

def get_pipeline_for_lang(lang: Optional[str]):
    global _zh_pipe, _en_pipe
    if pipeline is None:
        return None
    if lang == "zh":
        if _zh_pipe is None:
            # A multilingual model often works for ZH as a PoC; replace with a zh-specific fine-tuned model as needed.
            _zh_pipe = pipeline("sentiment-analysis", model="nlptown/bert-base-multilingual-uncased-sentiment")
        return _zh_pipe
    else:
        if _en_pipe is None:
            _en_pipe = pipeline("sentiment-analysis", model="nlptown/bert-base-multilingual-uncased-sentiment")
        return _en_pipe
