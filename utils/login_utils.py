from services import get_user_information_for_login
from utils.password_utils import verify_password
from fastapi import HTTPException
from .create_tokens import create_tokens

def login(username:str,password:str) -> dict:
  try:
    user_info= get_user_information_for_login(username=username)
    if user_info is None:
      raise HTTPException(status_code=432, detail="Username does not exist")
    
    if not verify_password(plain_password=password,hashed_password=user_info["password"]):
      raise HTTPException(status_code=433,detail="Incorrect password")

    claims = {
        "id": user_info["id"],
        "username": user_info["username"],
        "fullname": user_info["fullname"]
    }

    tokens_info=create_tokens(user_info=claims)
  
    return {
      "id":claims["id"],
      "username":claims["username"],
      "fullname":claims["fullname"],
      "access_token":tokens_info["access_token"],
      "refresh_token":tokens_info["refresh_token"],
      "access_token_expiry":tokens_info["access_token_expiry"]
    }
  except HTTPException:
    raise
  except Exception as e:
      raise HTTPException(status_code=500, detail=str(e))