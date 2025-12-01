from fastapi import FastAPI, Request

app = FastAPI()

@app.post("/webhook/payment")
async def payment_webhook(request: Request):
    payload = await request.json()
    event_type = payload["event"]
    print("Received event:", event_type)
    return {"status": "ok"}
FAILURES = 0
OPEN = False

def call_partner_api():
    global FAILURES, OPEN

    if OPEN:
        raise RuntimeError("Circuit open – external API is down")

    try:
        resp = requests.get("https://partner.com/api")
        resp.raise_for_status()
        FAILURES = 0
        return resp.json()
    except requests.exceptions.RequestException:
        FAILURES += 1
        if FAILURES >= 3:
            OPEN = True   # Open the circuit
        raise