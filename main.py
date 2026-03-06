from fastapi import FastAPI
from transformers import pipeline

app = FastAPI()

generator = pipeline("text-generation", model="gpt2")

@app.get("/")
def home():
    return {"message": "LLM Inference API Running"}

@app.post("/generate")
def generate_text(prompt: str):
    result = generator(prompt, max_length=50)
    return {"output": result[0]["generated_text"]}
