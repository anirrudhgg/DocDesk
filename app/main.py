from fastapi import FastAPI

from app.config import get_settings

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Self-hosted document assistant for small businesses",
)


@app.get("/health")
def health() -> dict[str, str]:
    """Report that the API is running and in which environment."""
    return {"status": "ok", "environment": settings.environment}
