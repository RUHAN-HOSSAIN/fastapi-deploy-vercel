from fastapi import FastAPI
from app.api.router import api_router

app = FastAPI(
    title="AI Hackathon API",
    description="Backend API for AI Hackathon",
    version="1.0.0"
)

# Register all API routes
app.include_router(api_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Hackathon API"
    }