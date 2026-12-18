from fastapi import FastAPI

app = FastAPI(title="EduSpace API", version="0.1.0")


@app.get("/health", tags=["health"])
def health() -> dict[str, str]:
    """Healthcheck endpoint used by Docker and CI."""
    return {"status": "ok"}
