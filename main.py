from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="SupportGPT API", version="0.1.0")


class SupportRequest(BaseModel):
    message: str


@app.get("/health")
def health():
    return {"status": "ok", "project": "SupportGPT"}


@app.post("/support/analyze")
def analyze_support_request(payload: SupportRequest):
    # TODO: Implement intent detection, sentiment analysis, retrieval,
    # ticket creation, and escalation. This response is only a scaffold.
    return {
        "received": True,
        "message": payload.message,
        "status": "demo_scaffold",
        "next_step": "Implement and test the support-agent workflow."
    }
