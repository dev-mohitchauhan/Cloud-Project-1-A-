from fastapi import FastAPI

app = FastAPI(title="My Web API")


@app.get("/")
def root():
    return {"message": "Deployed automatically by my CI/CD pipeline!"}


@app.get("/health")
def health():
    return {"status": "ok"}