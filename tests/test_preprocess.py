import pandas as pd
from src.preprocess import preprocess_df

def test_preprocess_basic():
    df = pd.DataFrame({
        "id":[1],
        "fecha":["2026-04-01T09:12:00"],
        "titulo":["Prueba Título"],
        "descripcion":["Descripcion ejemplo"]
    })
    df["fecha"] = pd.to_datetime(df["fecha"])
    out = preprocess_df(df)
    assert "text" in out.columns
    assert out["text"].iloc[0] != ""