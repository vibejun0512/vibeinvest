from fastapi import FastAPI

app = FastAPI(title="VibeInvest API")

@app.get("/")
def read_root():
    return {"message": "Welcome to VibeInvest API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
