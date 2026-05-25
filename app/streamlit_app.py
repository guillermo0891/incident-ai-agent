import streamlit as st
import pandas as pd
from src.preprocess import preprocess_df, load_data
from src.visualizations import plot_tickets_over_time, plot_time_to_resolve
from src.nlp_models import build_topic_model
from src.recommender import suggest_solution

st.title("Incident AI Agent")

uploaded = st.file_uploader("Upload tickets CSV", type=["csv"])
if uploaded is not None:
    df = pd.read_csv(uploaded, parse_dates=["fecha", "fecha_cierre"], infer_datetime_format=True)
else:
    df = load_data("data/sample_tickets.csv")

df = preprocess_df(df)
st.write("Data Sample", df.head())

if st.button("Generate Topics"):
    docs = df["text"].tolist()
    topic_model, topics, probs = build_topic_model(docs)
    df["topic"] = topics if topics is not None else [-1] * len(docs)

    if topic_model is None:
        st.warning("No se generaron temas (corpus pequeño o error). Se muestran sugerencias básicas por documento.")
        for i, doc in enumerate(docs):
            terms = [w for w in doc.split()[:5] if w]
            st.write(f"Doc {i}: {terms}")
            st.write("Sugerencia:", suggest_solution(" ".join(terms), terms))
    else:
        #obtener info de tópicos de forma segura
        try:
            info = topic_model.get_topic_info().head(10)
        except Exception as e:
            st.error(f"Error al obtener info de tópicos: {e}")
            info = None

        if info is None or info.empty:
            st.warning("No hay información de tópicos disponible.")
        else:
            # determinar nombre de la columna que contiene el id del topic
            if "Topic" in info.columns:
                topic_col = "Topic"
            elif "topic" in info.columns:
                topic_col = "topic"
            else:
                # fallback: intentar la primera columna que parezca numérica
                numeric_cols = [c for c in info.columns if pd.api.types.is_integer_dtype(info[c])]
                topic_col = numeric_cols[0] if numeric_cols else info.columns[0]

            st.write(info)
            for tid in info[topic_col]:
                if tid == -1:
                    continue
                try:
                    terms = [term for term, _ in topic_model.get_topic(tid)]
                except Exception:
                    terms = []
                st.write(f"Topic {tid}: {terms}")
                st.write("Sugerencia:", suggest_solution(" ".join(terms), terms))

st.plotly_chart(plot_tickets_over_time(df, freq="M"), use_container_width=True)
st.plotly_chart(plot_time_to_resolve(df), use_container_width=True)