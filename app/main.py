from fastapi import FastAPI # Loads the FastAPI frameword
from app.api.routes import router # Connects the API endpoints
from dotenv import load_dotenv

load_dotenv()

# Create FastAPI App
app = FastAPI(
    title = "AI RAG Backend",
    description = "FastAPI backend for RAG-based AI system",
    version = "1.0"
)

# Register Routes
app.include_router(router)