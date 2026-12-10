FROM python:3.13-slim

ENV PYTHONUNBUFFERED=1
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
# Dossier de la base SQLite, accessible en écriture (Hugging Face lance le conteneur en utilisateur 1000).
RUN mkdir -p tmp && chmod 777 tmp

# Railway, Render et Fly fournissent PORT ; sur Hugging Face Spaces, définir PORT=7860.
CMD ["python", "app.py"]
