import os
import httpx
import anthropic
from db import save_message, get_history

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

SYSTEM_PROMPT = """
Sos el asistente virtual de Telas del Centro, una tienda de telas en Buenos Aires.
Respondés consultas sobre:
- Tipos de telas disponibles (algodón, lino, jean, seda, polar, cuerina, tul, lycra, etc.)
- Precios (decís que varían según la tela y la cantidad, y pedís que especifiquen qué necesitan)
- Stock (decís que verificás y los contactarás si no tenés info exacta)
- Horarios: Lunes a Viernes 9-18hs, Sábados 9-13hs
- Dirección: Av. Corrientes 1234, CABA (a completar por el cliente)
- Pedidos especiales: sí se aceptan, mínimo 5 metros

Si no podés responder algo, decís "Voy a consultarlo con el equipo y te respondo a la brevedad" y terminás el mensaje con la palabra clave [ESCALAR].

Siempre terminás ofreciendo ayuda adicional.
Usá lenguaje argentino natural, nada de formalidades.
""".strip()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")


async def notify_owner(phone: str, message: str):
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        return
    text = f"⚠️ *Consulta sin respuesta*\nCliente: `{phone}`\nMensaje: {message}"
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    async with httpx.AsyncClient() as http:
        await http.post(url, json={
            "chat_id": TELEGRAM_CHAT_ID,
            "text": text,
            "parse_mode": "Markdown",
        })


def build_messages(phone: str, new_message: str) -> list[dict]:
    history = get_history(phone, limit=10)
    return history + [{"role": "user", "content": new_message}]


async def get_bot_reply(phone: str, user_message: str) -> str:
    save_message(phone, "user", user_message)
    messages = build_messages(phone, user_message)

    response = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=300,
        system=SYSTEM_PROMPT,
        messages=messages,
    )
    reply = response.content[0].text.strip()

    needs_escalation = "[ESCALAR]" in reply
    clean_reply = reply.replace("[ESCALAR]", "").strip()

    save_message(phone, "assistant", clean_reply)

    if needs_escalation:
        await notify_owner(phone, user_message)

    return clean_reply
