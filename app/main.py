from fastapi import FastAPI

app = FastAPI(title="My Web API")


@app.get("/")
def root():
    return {"message": "Hello from my containerized API!"}


@app.get("/health")
def health():
    return {"status": "ok"}