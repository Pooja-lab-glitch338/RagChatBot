#!/bin/sh
set -e

# Start Ollama's server in the background
ollama serve &

# Wait until it's actually accepting requests before starting the app
until curl -sf http://127.0.0.1:11434/api/tags > /dev/null 2>&1; do
  sleep 1
done

exec streamlit run app.py \
  --server.port=7860 \
  --server.address=0.0.0.0 \
  --server.headless=true \
  --server.enableCORS=false \
  --server.enableXsrfProtection=false
