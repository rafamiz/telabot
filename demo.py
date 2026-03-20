"""
demo.py -- Simulates 5 typical customer conversations for the fabric store bot.
Runs without any installed packages (no real API key needed).
"""

import sys
import os
import sqlite3
from datetime import datetime

# ── Minimal inline DB so demo runs standalone ─────────────────────────────────
DB_PATH = "demo_telabot.db"

def _init():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        phone TEXT, role TEXT, content TEXT, timestamp TEXT)""")
    conn.commit()
    conn.close()

def _save(phone, role, content):
    conn = sqlite3.connect(DB_PATH)
    conn.execute("INSERT INTO messages VALUES (NULL,?,?,?,?)",
                 (phone, role, content, datetime.utcnow().isoformat()))
    conn.commit()
    conn.close()

# ── Simulated bot responses (what GPT-4o-mini would return) ───────────────────
CONVERSATIONS = [
    {
        "title": "Consulta de stock -- Polar",
        "phone": "5491112345678",
        "turns": [
            ("hola quiero saber si tienen polar",
             "Hola! Si, tenemos polar en varios colores y gramajes. "
             "Tenes algun color o cantidad en mente? Asi te doy mas info."),
            ("si, necesito 3 metros azul",
             "Perfecto! Para el polar azul, en cuanto al metraje de 3m no hay problema. "
             "Paso a verificar el stock exacto. Cualquier otra duda avisame!"),
        ],
    },
    {
        "title": "Consulta de precio -- Jean",
        "phone": "5491187654321",
        "turns": [
            ("cuanto sale el metro de jean",
             "El precio del jean varia segun el gramaje y la calidad. "
             "Me contas para que lo necesitas y cuantos metros mas o menos? "
             "Asi te paso un precio mas preciso. Cualquier cosa aca estamos!"),
        ],
    },
    {
        "title": "Pedido especial para empresa",
        "phone": "5491198765432",
        "turns": [
            ("hacen pedidos especiales para empresas",
             "Si, hacemos pedidos especiales! El minimo es 5 metros por tela. "
             "Para empresas podemos trabajar con cantidades mas grandes tambien. "
             "Que tipo de tela necesitarian y en que volumen? Te puedo ayudar con algo mas?"),
        ],
    },
    {
        "title": "Horarios de atencion",
        "phone": "5491156781234",
        "turns": [
            ("estan abiertos los domingos",
             "Los domingos no abrimos, che. Nuestros horarios son:\n"
             "  - Lunes a Viernes: 9 a 18hs\n"
             "  - Sabados: 9 a 13hs\n"
             "Si necesitas algo urgente podes escribirnos por aca igual. En que mas te ayudo?"),
        ],
    },
    {
        "title": "Consulta compleja -- escalada al dueno",
        "phone": "5491165432187",
        "turns": [
            ("necesito saber si tienen tela ignifuga certificada para un proyecto",
             "Voy a consultarlo con el equipo y te respondo a la brevedad. "
             "Tenes algun detalle del proyecto que nos pueda ayudar? "
             "Te puedo ayudar con algo mas?\n"
             "[>> Notificacion enviada al dueno via Telegram]"),
        ],
    },
]

SEPARATOR = "-" * 60


def run_demo():
    _init()
    print("\nTELABOT - Telas del Centro - Demo de conversaciones\n")
    print(SEPARATOR)

    for i, conv in enumerate(CONVERSATIONS, 1):
        phone = conv["phone"]
        print(f"\n[{i}] {conv['title']}")
        for user_msg, bot_reply in conv["turns"]:
            _save(phone, "user", user_msg)
            _save(phone, "assistant", bot_reply)
            print(f"    Cliente  : {user_msg}")
            for line in bot_reply.splitlines():
                print(f"    Asistente: {line}")
        print()

    print(SEPARATOR)
    print("[OK] Demo completado. 5 conversaciones simuladas.")
    print()
    print("Para levantar el servidor real:")
    print("  pip install -r requirements.txt")
    print("  cp .env.example .env   # completar las variables")
    print("  uvicorn main:app --reload")
    print()

    # Clean up demo db
    try:
        os.remove(DB_PATH)
    except OSError:
        pass


if __name__ == "__main__":
    run_demo()
