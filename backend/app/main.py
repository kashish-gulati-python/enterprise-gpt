from fastapi import FastAPI
from config import APP_NAME, ENV
from logger import logger
from models.common import HealthResponse, MessageResponse
from contextlib import asynccontextmanager

# 1. Define the lifespan function
@asynccontextmanager
async def lifespan(app: FastAPI):
    # --- Startup ---
    print("Starting up...")
    # Initialize DB, load models, etc.
    yield
    # --- Shutdown ---
    print("Shutting down...")
    # Clean up resources

app = FastAPI(title=APP_NAME, lifespan=lifespan)


@app.get("/", response_model=MessageResponse)
def home():
    logger.info("Home endpoint called")
    return {"message": f"Welcome to {APP_NAME}"}


@app.get("/health", response_model=HealthResponse)
def health():
    logger.info("Health check endpoint called")
    return {"status": "OK"}
