import hmac
import logging
import os
import sys
from contextlib import asynccontextmanager
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from aiogram.types import Update
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from .database import Base, engine, migrate
from .routers import admin, auth, bot, menu, orders

from bot.bot import bot as telegram_bot
from bot.bot import dp


logging.basicConfig(level=logging.INFO)

WEBHOOK_PATH = "/telegram/webhook"


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    FastAPI ishga tushganda Telegram webhook o'rnatiladi.
    Server to'xtaganda bot sessiyasi yopiladi.
    """
    webhook_base_url = os.getenv("WEBHOOK_BASE_URL", "").rstrip("/")
    webhook_secret = os.getenv("TELEGRAM_WEBHOOK_SECRET", "")

    if webhook_base_url:
        if not webhook_secret:
            raise RuntimeError(
                "WEBHOOK_BASE_URL mavjud, lekin TELEGRAM_WEBHOOK_SECRET yo'q"
            )

        await telegram_bot.set_webhook(
            url=f"{webhook_base_url}{WEBHOOK_PATH}",
            secret_token=webhook_secret,
        )

        logging.info("Telegram webhook muvaffaqiyatli o'rnatildi")
    else:
        logging.info("Webhook sozlanmagan. WEBHOOK_BASE_URL kutilmoqda.")

    yield

    await telegram_bot.session.close()


Base.metadata.create_all(bind=engine)
migrate()

app = FastAPI(
    title="AKCHA BURGER API",
    lifespan=lifespan,
)

app.include_router(auth.router)
app.include_router(menu.router)
app.include_router(orders.router)
app.include_router(bot.router)
app.include_router(admin.router)


# Telegram webhook endpoint
@app.post(WEBHOOK_PATH, include_in_schema=False)
async def telegram_webhook(request: Request):
    webhook_secret = os.getenv("TELEGRAM_WEBHOOK_SECRET", "")

    if not webhook_secret:
        raise HTTPException(
            status_code=503,
            detail="Telegram webhook sozlanmagan",
        )

    received_secret = request.headers.get(
        "X-Telegram-Bot-Api-Secret-Token", ""
    )

    if not hmac.compare_digest(received_secret, webhook_secret):
        raise HTTPException(status_code=403, detail="Forbidden")

    try:
        update_data = await request.json()

        update = Update.model_validate(
            update_data,
            context={"bot": telegram_bot},
        )

        await dp.feed_update(telegram_bot, update)

        return {"ok": True}

    except Exception:
        logging.exception("Telegram webhook xatosi")
        raise HTTPException(
            status_code=500,
            detail="Webhook processing error",
        )


FRONTEND = Path(__file__).resolve().parents[2] / "frontend"
admin.UPLOAD_DIR.mkdir(exist_ok=True)

app.mount("/static", StaticFiles(directory=FRONTEND), name="static")
app.mount("/uploads", StaticFiles(directory=admin.UPLOAD_DIR), name="uploads")


@app.get("/", include_in_schema=False)
def index():
    return FileResponse(FRONTEND / "index.html")


@app.get("/admin", include_in_schema=False)
def admin_page():
    return FileResponse(FRONTEND / "admin.html")
