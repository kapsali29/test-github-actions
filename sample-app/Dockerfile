FROM python:3.12-slim

WORKDIR /app
RUN useradd --create-home --uid 10001 appuser

COPY pyproject.toml ./
COPY src ./src
RUN pip install --no-cache-dir .

USER 10001
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/healthz')"

CMD ["uvicorn", "sample_app.main:app", "--host", "0.0.0.0", "--port", "8000"]
