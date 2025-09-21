from datetime import datetime, timedelta, timezone
from jose import jwt
from dotenv import load_dotenv
import os

load_dotenv()

ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))
ACCESS_TOKEN_SECRET_KEY=os.getenv("ACCESS_TOKEN_JWT_SECRET_KEY")
ACCESS_TOKEN_ALGORITHM=os.getenv("ACCESS_TOKEN_JWT_ALGORITHM")
REFRESH_TOKEN_EXPIRE_DAYS = int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS"))
REFRESH_TOKEN_SECRET_KEY=os.getenv("REFRESH_TOKEN_JWT_SECRET_KEY")
REFRESH_TOKEN_ALGORITHM=os.getenv("REFRESH_TOKEN_JWT_ALGORITHM")

def generate_token(data: dict, token_type: str = "access"):
    """
    Creates a JWT token.
    
    Parameters:
        data (dict): Payload data, e.g., {"sub": "username"}
        token_type (str): "access" or "refresh"
    
    Returns:
        str: Encoded JWT token
    """
    to_encode = data.copy()
    
    if token_type == "access":
        expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    elif token_type == "refresh":
        expire = datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    else:
        raise ValueError("token_type must be 'access' or 'refresh'")
    
    to_encode.update({"exp": expire})
    if token_type == "access":
        token = jwt.encode(to_encode, ACCESS_TOKEN_SECRET_KEY, algorithm=ACCESS_TOKEN_ALGORITHM)
    elif token_type == "refresh":
        token = jwt.encode(to_encode, REFRESH_TOKEN_SECRET_KEY, algorithm=REFRESH_TOKEN_ALGORITHM)
    else:
        raise ValueError("token_type must be 'access' or 'refresh'")
    return {"token": token, "expiry": expire}