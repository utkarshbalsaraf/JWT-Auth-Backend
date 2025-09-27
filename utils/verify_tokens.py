from jose import jwt
from jose.exceptions import ExpiredSignatureError, JWTError
import os
from dotenv import load_dotenv
load_dotenv()

ACCESS_TOKEN_SECRET_KEY=os.getenv("ACCESS_TOKEN_JWT_SECRET_KEY")
ACCESS_TOKEN_ALGORITHM=os.getenv("ACCESS_TOKEN_JWT_ALGORITHM")
REFRESH_TOKEN_SECRET_KEY=os.getenv("REFRESH_TOKEN_JWT_SECRET_KEY")
REFRESH_TOKEN_ALGORITHM=os.getenv("REFRESH_TOKEN_JWT_ALGORITHM")

def verify_token(token: str, token_type: str = "access") -> dict:
    """
    Verify a JWT token (access or refresh) and return detailed info.

    Args:
        token (str): JWT token string
        token_type (str): "access" or "refresh"

    Returns:
        dict: {
            "valid": bool,
            "reason": str,
            "payload": dict | None,
            "token_type": str
        }
    """
    if token_type == "access":
        secret = ACCESS_TOKEN_SECRET_KEY
        algorithm = ACCESS_TOKEN_ALGORITHM
    elif token_type == "refresh":
        secret = REFRESH_TOKEN_SECRET_KEY
        algorithm = REFRESH_TOKEN_ALGORITHM
    else:
        return {"valid": False, "reason": "Unknown token type", "payload": None, "token_type": token_type}
    
    try:
        payload = jwt.decode(token, secret, algorithms=[algorithm])
        return {"valid": True, "reason": "Token is valid", "payload": payload, "token_type": token_type}
    except ExpiredSignatureError:
        return {"valid": False, "reason": f"{token_type.capitalize()} token has expired", "payload": None, "token_type": token_type}
    except JWTError as e:
        return {"valid": False, "reason": f"{token_type.capitalize()} token is invalid or malformed", "payload": None, "token_type": token_type}