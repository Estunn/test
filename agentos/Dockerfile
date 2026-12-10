FROM python:3.13-slim

ENV PYTHONUNBUFFERED=1
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Railway, Render et Fly fournissent PORT ; 7777 par défaut.
CMD ["python", "app.py"]
