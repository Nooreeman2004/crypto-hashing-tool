from fastapi import APIRouter, HTTPException
from app.models.hash_request import HashRequest
from app.services import hashing_service

router = APIRouter(
    prefix="/hash",
    tags=["hashing"]
)

@router.post("/sha256")
async def hash_sha256(request: HashRequest):
    """
    Endpoint to return the SHA-256 hash of the input text.
    """
    try:
        hashed_value = hashing_service.generate_sha256(request.text)
        return {"algorithm": "SHA-256", "original_text": request.text, "hash": hashed_value}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/md5")
async def hash_md5(request: HashRequest):
    """
    Endpoint to return the MD5 hash of the input text.
    """
    try:
        hashed_value = hashing_service.generate_md5(request.text)
        return {"algorithm": "MD5", "original_text": request.text, "hash": hashed_value}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
