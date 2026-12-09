from fastapi import FastAPI

app = FastAPI(
    title="AI Hackathon API",
    description="Backend API for AI Hackathon",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "Welcome to AI Hackathon API"}


@app.api_route("/health", methods=["GET", "HEAD"])
def health_check():
    return {
        "status": "healthy",
        "message": "API is running successfully.",
        "name": "Ruhan Hossain"
    }
