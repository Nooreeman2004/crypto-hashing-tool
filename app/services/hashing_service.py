import hashlib

def generate_sha256(text: str) -> str:
    """
    Generates a SHA-256 hash of the input text.
    """
    return hashlib.sha256(text.encode('utf-8')).hexdigest()

def generate_md5(text: str) -> str:
    """
    Generates an MD5 hash of the input text.
    """
    return hashlib.md5(text.encode('utf-8')).hexdigest()
