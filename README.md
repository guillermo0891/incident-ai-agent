# Incident-AI-Agent

Agent AI para analizar tiquetes de incidentes, generar gráficos de tendencias y sugerir soluciones.

Incluye:
- Ingesta y preprocesado (CSV)
- Modelado de temas (BERTopic + SBERT)
- Clasificación simple de prioridad
- Visualizaciones con Plotly
- API con FastAPI
- Frontend demo con Streamlit
- CI: GitHub Actions (lint, tests, docker build)

Instrucciones rápidas
1. Clonar:
   git clone <repo>
2. Construir imagen:
   docker build -t incident-ai-agent:latest .
3. Ejecutar local:
   docker run -p 8000:8000 incident-ai-agent:latest
   Streamlit: docker run -p 8501:8501 incident-ai-agent:latest streamlit run app/streamlit_app.py
4. API endpoints:
   - GET /health
   - POST /analyze  (multipart/form-data file=CSV)

# Interface

http://127.0.0.1:8501/

![alt text](example1-1.JPG)

![alt text](example2-1.JPG)

![alt text](example3-1.JPG)

![alt text](example4-1.JPG)

![alt text](example5-1.JPG)