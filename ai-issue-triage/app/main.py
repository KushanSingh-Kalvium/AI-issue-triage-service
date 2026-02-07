from fastapi import FastAPI
from app.api.health import router as health_router
from app.core.config import settings
from app.core.logging import request_id_middleware

app = FastAPI(title=settings.app_name)

app.middleware("http")(request_id_middleware)

app.include_router(health_router)
