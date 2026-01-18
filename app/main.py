from fastapi import FastAPI
from app.routers import hash_router

app = FastAPI(
    title="Simple Cryptographic Hashing API",
    description="A FastAPI backend to generate SHA-256 and MD5 hashes.",
    version="1.0.0"
)

# Include hashing routes
app.include_router(hash_router.router)

@app.get("/")
async def root():
    """
    Root endpoint for health check.
    """
    return {"message": "Welcome to the Cryptographic Hashing API. Visit /docs for more information."}
