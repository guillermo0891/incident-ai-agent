import pandas as pd
import re
from typing import Optional

_nlp = None

def _get_spacy():
    """Lazy-load spaCy model; return None if not available."""
    global _nlp
    if _nlp is None:
        try:
            import spacy  # local import to avoid heavy startup cost
            _nlp = spacy.load("es_core_news_sm")
        except Exception:
            _nlp = None
    return _nlp

def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["fecha", "fecha_cierre"], infer_datetime_format=True)
    return df

def clean_text(text: str) -> str:
    if pd.isna(text):
        return ""
    text = str(text).lower()
    text = re.sub(r"http\S+|\n", " ", text)
    text = re.sub(r"[^a-záéíóúüñ0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def preprocess_df(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["titulo_clean"] = df.get("titulo", "").fillna("").apply(clean_text)
    df["desc_clean"] = df.get("descripcion", "").fillna("").apply(clean_text)
    df["text"] = (df["titulo_clean"] + " " + df["desc_clean"]).str.strip()
    if "fecha" in df.columns:
        df["mes"] = df["fecha"].dt.to_period("M")
    # Optional: tokenization using spaCy only if model is available
    # nlp = _get_spacy()
    # if nlp is not None:
    #     df["text_spacy"] = df["text"].apply(lambda t: " ".join([tok.text for tok in nlp(t)]))
    return df