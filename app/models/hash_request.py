from pydantic import BaseModel, Field

class HashRequest(BaseModel):
    """
    Model for hashing requests.
    Validates that the input text is provided and not empty.
    """
    text: str = Field(..., min_length=1, description="The text to be hashed")
