from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine
from models import Base
from handlers import product_router
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL", "mysql+pymysql://artaku_user:artaku_password@localhost:3306/artaku_db")

# Create database engine and tables
engine = create_engine(DATABASE_URL)
Base.metadata.create_all(bind=engine)

# FastAPI app
app = FastAPI(
    title="Artaku Product Management API",
    description="REST API untuk mengelola data produk",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root endpoint
@app.get("/", tags=["Root"])
async def root():
    return {"message": "Artaku Product Management API", "version": "1.0.0"}

# Include routers
app.include_router(product_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
