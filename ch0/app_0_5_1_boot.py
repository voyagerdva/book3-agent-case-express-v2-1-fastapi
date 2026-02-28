# ch0/app_0_5_1_boot.py

from __future__ import annotations
from fastapi import FastAPI
from pydantic import BaseModel, Field

class PredictRequest(BaseModel):
    text: str = Field(min_length=1, description="User input text")


class PredictResponse(BaseModel):
    result: str

app = FastAPI(title="Agent Case Express v2.1")

@app.get("/health")
async def health() -> dict:
    return {"ok": True}

@app.post("/predict", response_model=PredictResponse)
async def predict(payload: PredictRequest) -> PredictResponse:
    normalized = payload.text.strip()
    resultText = f"echo: {normalized}"
    return PredictResponse(result=resultText)
