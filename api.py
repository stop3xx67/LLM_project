from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from chain import main


app = FastAPI()


class AnalyzeRequest(BaseModel):
    text: str


@app.get("/")
def home():
    return {"message": "LLM Pipeline API is running"}


@app.post("/analyze")
def analyze(request: AnalyzeRequest):
    result = main(request.text)

    if result is None:
        raise HTTPException(
            status_code=503,
            detail="Не удалось обработать текст"
        )

    return result