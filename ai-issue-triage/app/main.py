from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.api.health import router as health_router
from app.api.issues import router as issues_router
from app.core.config import settings
from app.core.logging import request_id_middleware
from app.core.database import engine, Base
from app.services.embeddings import get_model
from app.models import issue  

import app.models.issue
import app.models.triage_result
import app.models.issue_embedding  


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    Base.metadata.create_all(bind=engine)
    get_model()
    yield
    # Shutdown (nothing yet)


app = FastAPI(
    title=settings.app_name,
    lifespan=lifespan
)

app.middleware("http")(request_id_middleware)

app.include_router(health_router)
app.include_router(issues_router)
