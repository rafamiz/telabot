# Task: Build WhatsApp bot for a fabric/telas store

## Context
Client sells telas (fabrics) in Buenos Aires. Gets ~100 WhatsApp messages/day.
Needs a bot that:
1. Answers common questions automatically (stock, prices, types of fabric, location, hours)
2. Can proactively message clients with promotions
3. Notifies owner when it can't answer something

## Stack
- Python + FastAPI (same as nutribot)
- OpenAI GPT-4o-mini for AI responses
- Telegram for owner notifications (use same bot token pattern)
- SQLite for conversation history
- Runs on Railway

## Bot personality
- Name: "Asistente de [Nombre del negocio]"  
- Friendly, helpful, concise
- Speaks Spanish (Argentina)
- Handles: stock queries, prices, fabric types, location, hours, custom orders

## System prompt
```
Sos el asistente virtual de una tienda de telas en Buenos Aires.
Respondés consultas sobre:
- Tipos de telas disponibles (algodón, lino, jean, seda, polar, etc.)
- Precios (decís que varían y pedís que especifiquen qué necesitan)
- Stock (decís que verifiqués y los contactarás si no tenés info exacta)
- Horarios: Lunes a Viernes 9-18hs, Sábados 9-13hs
- Dirección: [A completar por el cliente]
- Pedidos especiales: sí se aceptan, mínimo 5 metros

Si no podés responder algo, decís "Voy a consultarlo con el equipo y te respondo a la brevedad" y notificás al dueño.

Siempre terminás ofreciendo ayuda adicional.
Usá lenguaje argentino natural, nada de formalidades.
```

## Files to create
- main.py (FastAPI app with /webhook POST endpoint)
- bot.py (conversation logic, OpenAI calls)
- db.py (SQLite for conversation history)
- requirements.txt
- Procfile (for Railway)
- .env.example

## Webhook
POST /webhook
Body: {"from": "5491112345678", "message": "hola quiero saber si tienen polar", "timestamp": "..."}
Response: {"reply": "Hola! Sí tenemos polar, ¿en qué colores o cantidad necesitás?"}

## Also create a demo script
demo.py — simulates 5 typical customer conversations to show the client

## After building
Run: python demo.py to show example conversations
Then: git init && git add -A && git commit -m "feat: telabot WhatsApp bot for fabric store"
Then: openclaw system event --text "Done: telabot ready. Run python demo.py to see demo conversations." --mode now
