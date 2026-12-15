import os
import uuid
import requests
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

app = FastAPI()
templates = Jinja2Templates(directory="templates")

YOOKASSA_SHOP_ID = os.getenv("YOOKASSA_SHOP_ID", "ваш_shop_id")
YOOKASSA_SECRET_KEY = os.getenv("YOOKASSA_SECRET_KEY", "ваш_секретный_ключ")
BOT_TOKEN = os.getenv("BOT_TOKEN", "токен_вашего_бота")
ADMIN_ID = os.getenv("ADMIN_ID", "ваш_telegram_id")

PACKAGES = {
    50: 84,
    75: 125,
    100: 165,
    150: 249,
    250: 415,
    350: 580,
    500: 825,
    750: 1240,
    1000: 1650,
}

class OrderRequest(BaseModel):
    username: str
    stars: int

def send_telegram_message(text: str):
    tg_host = "api." + "telegram.org"
    url = f"https://{tg_host}/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": ADMIN_ID,
        "text": text,
        "parse_mode": "HTML"
    }
    requests.post(url, json=payload)

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "packages": PACKAGES})

@app.post("/create-payment")
async def create_payment(order: OrderRequest, request: Request):
    if order.stars not in PACKAGES:
        raise HTTPException(status_code=400, detail="Неверный пакет звёзд")
    
    clean_username = order.username.strip().lstrip("@")
    if not clean_username:
        raise HTTPException(status_code=400, detail="Введите корректный username")

    amount = PACKAGES[order.stars]
    idempotence_key = str(uuid.uuid4())
    base_url = str(request.base_url).rstrip("/")
    yk_url = "https://api." + "yookassa.ru/v3/payments"

    response = requests.post(
        yk_url,
        auth=(YOOKASSA_SHOP_ID, YOOKASSA_SECRET_KEY),
        headers={"Idempotence-Key": idempotence_key},
        json={
            "amount": {"value": f"{amount}.00", "currency": "RUB"},
            "confirmation": {
                "type": "redirect",
                "return_url": f"{base_url}/?status=success"
            },
            "capture": True,
            "description": f"GetStars: {order.stars} Stars для @{clean_username}",
            "metadata": {
                "username": clean_username,
                "stars": order.stars,
                "amount": amount
            }
        }
    )

    if response.status_code != 200:
        raise HTTPException(status_code=500, detail="Ошибка создания платежа в ЮKassa")

    data = response.json()
    return JSONResponse({"payment_url": data["confirmation"]["confirmation_url"]})

@app.post("/yookassa-webhook")
async def yookassa_webhook(request: Request):
    event = await request.json()
    if event.get("event") == "payment.succeeded":
        payment = event.get("object", {})
        meta = payment.get("metadata", {})
        username = meta.get("username", "неизвестно")
        stars = meta.get("stars", 0)
        amount = meta.get("amount", 0)

        msg = (
            f"⭐️ <b>Новый оплаченный заказ в GetStars!</b>\n\n"
            f"👤 Получатель: @{username}\n"
            f"✨ Количество: <b>{stars} Stars</b>\n"
            f"💰 Оплачено: <b>{amount} ₽</b>\n\n"
            f"👉 Отправьте звёзды пользователю через @PremiumBot или профиль Telegram."
        )
        send_telegram_message(msg)
    return {"status": "ok"}
