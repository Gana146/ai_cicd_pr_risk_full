from fastapi import FastAPI, Header, HTTPException, Request
import os
from .risk_model import rule_based_score

app = FastAPI()
API_KEY = os.environ.get('AI_CICD_API_KEY', 'localdev')

@app.post('/analyze')
async def analyze(req: Request, authorization: str = Header(None)):
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid authorization")

    token = authorization.split()[1]
    if token != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")

    payload = await req.json()
    return rule_based_score(payload)