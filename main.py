from fastapi import FastAPI

app = FastAPI(title="Prompt Guard")

@app.get("/")
def home():
    return {"message": "Prompt Guard is alive!"}

@app.get("/health")
def health():
    return {"status": "ok"}