# Task: Adapt telabot to use Anthropic Claude + Twilio webhook format

## Changes needed

### 1. Replace OpenAI with Anthropic in bot.py
- Remove openai imports, add anthropic
- Use: `import anthropic; client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))`
- Model: claude-haiku-3-5 (fast + cheap)
- API call:
```python
response = client.messages.create(
    model="claude-haiku-3-5",
    max_tokens=300,
    system=SYSTEM_PROMPT,
    messages=[{"role": "user", "content": user_message}]
)
return response.content[0].text
```

### 2. Update main.py to handle Twilio webhook format
Twilio sends POST with form data (not JSON):
- `From`: "whatsapp:+5491131774040"
- `Body`: "hola quiero polar"
- `To`: "whatsapp:+14155238886"

Response must be TwiML XML:
```python
from twilio.twiml.messaging_response import MessagingResponse

@app.post("/webhook")
async def webhook(request: Request):
    form = await request.form()
    from_number = form.get("From", "").replace("whatsapp:", "")
    body = form.get("Body", "")
    
    reply = await get_bot_reply(from_number, body)
    
    resp = MessagingResponse()
    resp.message(reply)
    return Response(content=str(resp), media_type="application/xml")
```

### 3. Update requirements.txt
Replace `openai` with `anthropic`
Add `twilio`

### 4. Install dependencies
pip install anthropic twilio

### 5. Test it starts without errors
python -c "from main import app; print('OK')"

### 6. Commit
git add -A && git commit -m "feat: switch to Anthropic Claude + Twilio webhook"

### 7. Notify
openclaw system event --text "Done: telabot ready with Claude + Twilio. Deploy to Railway and set webhook URL." --mode now
