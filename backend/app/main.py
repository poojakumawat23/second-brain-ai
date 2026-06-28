from fastapi import FastAPI

app = FastAPI(
    title="Second Brain AI Backend",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "Second Brain AI backend is running locally"}