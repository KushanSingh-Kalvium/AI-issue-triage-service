from fastapi import FastAPI
from contextlib import asynccontextmanager
import logging

from app.api.health import router as health_router
from app.api.issues import router as issues_router
from app.core.config import settings
from app.core.logging_config import request_id_middleware, logger
from app.core.database import engine, Base

# Import models so SQLAlchemy registers them
import app.models.issue
import app.models.triage_result
import app.models.issue_embedding


# ---- Logging hygiene (CRITICAL) ----
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("transformers").setLevel(logging.WARNING)
logging.getLogger("sentence_transformers").setLevel(logging.WARNING)
logging.getLogger("huggingface_hub").setLevel(logging.WARNING)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("starting application", extra={"request_id": "SYSTEM"})
    Base.metadata.create_all(bind=engine)
    yield
    # Shutdown
    logger.info("shutting down application", extra={"request_id": "SYSTEM"})


app = FastAPI(
    title=settings.app_name,
    lifespan=lifespan
)

# Request ID middleware
app.middleware("http")(request_id_middleware)

# Routers
app.include_router(health_router)
app.include_router(issues_router)
