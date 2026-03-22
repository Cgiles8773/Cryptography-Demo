from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from cipher import caesarcipher

class CaesarCandidate(BaseModel):
    score: float
    text: str

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/hello")
def hello():
    return {"message": "Hello from FastAPI!"}

@app.get("/api/caesar/decipher", response_model=list[CaesarCandidate])
def caesarDecipher(input: str):
    return [CaesarCandidate(score=score, text=text) for score, text in caesarcipher.decipher(input)]

@app.get("/api/caesar/encipher", response_model=str)
def caesarEncipher(input: str, shift: int):
    return caesarcipher.encipher(input, shift)