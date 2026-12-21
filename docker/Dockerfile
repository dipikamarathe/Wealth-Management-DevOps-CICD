# Stage 1: Builder
FROM python:3.13-slim AS builder

WORKDIR /install

COPY requirements.txt .

RUN pip install --no-cache-dir --prefix=/install/packages -r requirements.txt


# Stage 2: Final Image
FROM python:3.13-slim

WORKDIR /app

RUN useradd --create-home --uid 10001 appuser

USER appuser

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY --from=builder /install/packages /usr/local

COPY app/ .

HEALTHCHECK --interval=30s --timeout=10s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')"

EXPOSE 5000

CMD ["python", "main.py"]