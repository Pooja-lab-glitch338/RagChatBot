FROM python:3.11-slim

# --- Ollama (installed as root, binary lands in /usr/local/bin for all users) ---
# curl is kept (not purged) -- entrypoint.sh uses it for the readiness check at runtime.
RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates \
    && curl -fsSL https://ollama.com/install.sh | sh \
    && rm -rf /var/lib/apt/lists/*

# --- Non-root user (Hugging Face Spaces convention) ---
RUN useradd -m -u 1000 user
USER user
ENV HOME=/home/user \
    PATH=/home/user/.local/bin:$PATH

WORKDIR $HOME/app

COPY --chown=user requirements.txt .
RUN pip install --no-cache-dir --user --upgrade pip \
    && pip install --no-cache-dir --user -r requirements.txt

COPY --chown=user . .
RUN chmod +x entrypoint.sh

# Bake the model into the image so the Space doesn't re-download it on every
# cold start (free-tier Spaces sleep after inactivity and lose ephemeral state).
# `kill` (a shell builtin) is used instead of pkill, which isn't installed
# in this base image.
RUN ollama serve & \
    OLLAMA_PID=$! ; \
    sleep 5 && \
    ollama pull llama3.2:3b ; \
    kill $OLLAMA_PID || true

# Hugging Face Spaces (Docker SDK) expects the app on port 7860
EXPOSE 7860

ENTRYPOINT ["./entrypoint.sh"]
