FROM python:3.10-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN pip install --no-cache-dir numpy==1.24.4
COPY requirements.txt .
RUN python -m pip install --upgrade pip setuptools wheel && pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu torch torchvision torchaudio
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000
EXPOSE 8501

ENV PYTHONPATH=/app
CMD ["uvicorn", "src.api:app", "--host", "0.0.0.0", "--port", "8000"]