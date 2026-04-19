from fastapi import FastAPI
from database import engine, Base
from routers import api, chat

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="LLM API Gateway + Router")

# Include Routers
app.include_router(api.router, prefix="/api", tags=["Admin API"])
app.include_router(chat.router, prefix="/v1", tags=["OpenAI Compatible API"])

@app.get("/")
def read_root():
    return {"message": "Welcome to LLM API Gateway + Router"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
