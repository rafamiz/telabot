from fastapi import FastAPI, Request
from fastapi.responses import Response
from contextlib import asynccontextmanager
from twilio.twiml.messaging_response import MessagingResponse
from db import init_db
from bot import get_bot_reply


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="Telabot", lifespan=lifespan)


@app.post("/webhook")
async def webhook(request: Request):
    form = await request.form()
    from_number = form.get("From", "").replace("whatsapp:", "")
    body = form.get("Body", "")

    reply = await get_bot_reply(from_number, body)

    resp = MessagingResponse()
    resp.message(reply)
    return Response(content=str(resp), media_type="application/xml")


@app.get("/health")
async def health():
    return {"status": "ok"}
