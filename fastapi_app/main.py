from fastapi import FastAPI

from fastapi_app.api import api_router
from fastapi_app.core.config import settings


app = FastAPI(title=settings.app_name)
app.include_router(api_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
