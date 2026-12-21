from fastapi import FastAPI

app = FastAPI(title="sample-app")


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok"}
