from fastapi import FastAPI, Request, Header, HTTPException
from fastapi.responses import JSONResponse
from src.handlers.stammer import router as stammer_router
from src.handlers.test import router as test_router
import logging
import os

LOG_FILE = os.getenv("LOG_FILE", "path_to_log_file.log")

logging.basicConfig(
    format='%(asctime)s - %(levelname)s - %(message)s',
    level=logging.INFO,
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)

app = FastAPI(title="Webhook Sink API", version="1.0.0")

logger = logging.getLogger("webhook-sink")
logging.basicConfig(level=logging.INFO)

app.include_router(stammer_router)
app.include_router(test_router)

@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}

@app.get("/")
async def root():
    return {"status": "ok", "service": "webhook-sink"}
