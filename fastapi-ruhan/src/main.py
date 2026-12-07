from fastapi import FastAPI, status

app = FastAPI()

@app.get("/")
def root():
    return {
        "message": "Hello from Ruhan",
        "welcome": "Welcome to the Hackathon"
    }

@app.get("/health", status_code=status.HTTP_200_OK)
def health():
    return {
        "status": "Server Online what's up bro??"
    }