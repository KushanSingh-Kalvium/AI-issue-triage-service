from app.core.logging_config import logger

def log_info(message: str, request_id: str):
    logger.info(message, extra={"request_id": request_id})

def log_error(message: str, request_id: str):
    logger.error(message, extra={"request_id": request_id})
