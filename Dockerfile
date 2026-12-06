FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    DB_PATH=/app/data/bot.db

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY bot ./bot
COPY assets ./assets

# Mount a persistent volume here in Coolify so claims survive redeploys.
RUN mkdir -p /app/data

CMD ["python", "-m", "bot.main"]
