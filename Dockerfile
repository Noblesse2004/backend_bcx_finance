# ── Stage 1 : builder ───────────────────────────────────────────────────────
FROM python:3.12-slim AS builder

WORKDIR /app

# Dépendances système minimales pour asyncpg + argon2
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# ── Stage 2 : runner ────────────────────────────────────────────────────────
FROM python:3.12-slim AS runner

# Sécurité : utilisateur non-root
RUN addgroup --system appgroup && adduser --system --ingroup appgroup appuser

WORKDIR /app

# Copier les dépendances installées
COPY --from=builder /install /usr/local

# Copier le code source
COPY . .

# Droits sur le répertoire courant
RUN chown -R appuser:appgroup /app

USER appuser

EXPOSE 8000

# Lancement uvicorn en production
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "2"]
