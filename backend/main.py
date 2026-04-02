from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from cipher import caesarcipher
from cipher import vigenerecipher

class CaesarCandidate(BaseModel):
    score: float
    text: str
class VigenereCandidate(BaseModel):
    score: float
    text: str
    key: str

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

@app.get("/api/vigenere/decipher", response_model=list[VigenereCandidate])
def vigenereDecipher(input: str):
    return [VigenereCandidate(score=r["score"], text=r["plaintext"], key=r["key"]) for r in vigenerecipher.break_vigenere(input)]

@app.get("/api/vigenere/encipher", response_model=str)
def vigenereEncipher(input: str, key= str):
    return vigenerecipher.encipher(input, key)