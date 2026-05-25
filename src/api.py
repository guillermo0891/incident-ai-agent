from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
import pandas as pd
from io import StringIO

from .preprocess import preprocess_df, load_data
from .nlp_models import build_topic_model, train_priority_classifier
from .recommender import suggest_solution

app = FastAPI(title="Incident AI Agent")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    content = await file.read()
    s = content.decode("utf-8")
    df = pd.read_csv(StringIO(s), parse_dates=["fecha", "fecha_cierre"], infer_datetime_format=True)
    df = preprocess_df(df)
    docs = df["text"].fillna("").tolist()
    if not any(docs):
        return JSONResponse({"error": "No text data found"}, status_code=400)

    # build topics safely (nlp_models.build_topic_model puede devolver None)
    topic_model, topics, probs = build_topic_model(docs)
    df["topic"] = topics if topics is not None else [-1] * len(docs)

    suggestions = []
    if topic_model is None:
        # fallback: no topic model available — proporcionar sugerencias básicas por palabras clave
        for i, doc in enumerate(docs):
            # extraer términos más frecuentes simples (primeras palabras)
            terms = [w for w in doc.split()[:5] if w]
            suggestions.append({"doc_index": i, "topic": -1, "terms": terms,
                                "suggestion": suggest_solution(" ".join(terms), terms)})
        return {"topics": suggestions, "warning": "topic modeling not performed (corpus pequeño o error)"}

    # normal path: topic model produced results
    try:
        topics_info = topic_model.get_topic_info().head(10).to_dict(orient="records")
    except Exception:
        topics_info = []

    for t in topics_info:
        tid = t.get("Topic")
        if tid == -1:
            continue
        try:
            terms = [term for term, _ in topic_model.get_topic(tid)]
        except Exception:
            terms = []
        suggestions.append({"topic": tid, "terms": terms, "suggestion": suggest_solution(" ".join(terms), terms)})

    return {"topics": suggestions}