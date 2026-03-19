from dotenv import load_dotenv
from fastapi import APIRouter, Request, Header, HTTPException
from fastapi.responses import JSONResponse
import logging
import os

load_dotenv()

router = APIRouter(prefix="/webhooks", tags=["webhooks"])
logger = logging.getLogger("webhook-sink-stammer")

WEBHOOK_SHARED_SECRET = os.getenv("WEBHOOK_SHARED_SECRET", "")

@router.post("/stammer")
async def stammer_webhook(
    request: Request,
    x_webhook_secret: str | None = Header(default=None)
) -> JSONResponse:
    if x_webhook_secret != WEBHOOK_SHARED_SECRET:
        raise HTTPException(status_code=401, detail="Invalid webhook secret")

    raw_body = await request.body()

    try:
        payload = await request.json()
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid JSON payload")

    logger.info("Received webhook body: %s", raw_body.decode("utf-8", errors="replace"))

    # TODO enqueue or persist here

    return JSONResponse(
        status_code=202,
        content={"status": "accepted"}
    )

@router.get("/stammer")
async def root():
    return {"status": "ok", "service": "stammer-webhook-sink"}