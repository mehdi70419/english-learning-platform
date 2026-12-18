FROM python:3.14-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY mock_ai_service.py .

CMD ["uvicorn", "mock_ai_service:app", "--host", "0.0.0.0", "--port", "8001"]