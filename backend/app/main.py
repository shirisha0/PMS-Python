from fastapi import FastAPI

app = FastAPI(title="Product Management System")


@app.get("/api/health")
def health():
    return {"status": "ok"}