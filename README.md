# Incident-AI-Agent

Agent AI to analyze incident tickets, generate trend charts, and suggest solutions.

Includes:

* Ingestion and preprocessing (CSV)
* Topic modeling (BERTopic + SBERT)
* Simple priority classification
* Visualizations with Plotly
* API with FastAPI
* Demo frontend with Streamlit
* CI: GitHub Actions (lint, tests, docker build)

Quick instructions

1. Clone: git clone

2. Build image: docker build -t incident-ai-agent:latest .

3. Run locally: docker run -p 8000:8000 incident-ai-agent:latest

Streamlit: docker run -p 8501:8501 incident-ai-agent:latest streamlit run app/streamlit_app.py

4. API endpoints:

   GET /health
   POST /analyze (multipart/form-data file=CSV)


# Interface

http://127.0.0.1:8501/

![alt text](example1-1.JPG)

![alt text](example2-1.JPG)

![alt text](example3-1.JPG)

![alt text](example4-1.JPG)

![alt text](example5-1.JPG)