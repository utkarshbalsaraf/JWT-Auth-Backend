from .token_generator import generate_token    
from fastapi import HTTPException
from services import insert_token_info
from .hash_token import hash_token

def create_tokens(user_info: dict) -> dict:
    """
    Create access and refresh tokens for a user.
    """
    access_token = generate_token(data=user_info)
    refresh_token = generate_token(data=user_info, token_type="refresh")
    if not access_token["token"]:
      raise HTTPException(status_code=434,detail="Unable to generate access token")
    if not refresh_token["token"]:
      raise HTTPException(status_code=435,detail="Unable to generate refresh token")

    hashed_refresh_token = hash_token(token=refresh_token["token"])
    insert_token_info(Id=user_info["id"],RefreshToken=hashed_refresh_token)
    
    return{
      "access_token": access_token["token"],
      "refresh_token": refresh_token["token"],
      "access_token_expiry": access_token["expiry"]
    }
