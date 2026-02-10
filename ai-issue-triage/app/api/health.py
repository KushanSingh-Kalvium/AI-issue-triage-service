from fastapi import APIRouter, Request

from app.core.log_utils import log_info, log_error

router = APIRouter()

@router.get("/health")
def health_check(request: Request):
    try:
        log_info("health check", request.state.request_id)
        return {"status": "ok"}
    except Exception as exc:
        log_error(f"health check failed: {exc}", request.state.request_id)
        raise
