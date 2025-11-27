from fastapi import FastAPI
import random

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "OK"}

@app.get("/status")
def status():
    return {"charger": "online", "mode": "AC", "power_kw": 7.2}

@app.get("/telemetry")
def telemetry():
    return {
        "voltage": round(random.uniform(320, 415), 2),
        "current": round(random.uniform(8, 32), 2),
        "temperature": round(random.uniform(25, 80), 2)
    }