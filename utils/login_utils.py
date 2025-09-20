from services import get_user_information
from utils.password_utils import verify_password
from fastapi import HTTPException
from utils.token_generator import create_token
from services import insert_token_info

def login(username:str,password:str) -> dict:
  try:
    user_info= get_user_information(username=username)
    if user_info is None:
      raise HTTPException(status_code=431, detail="Username does not exist")
    
    if not verify_password(plain_password=password,hashed_password=user_info["password"]):
      raise HTTPException(status_code=432,detail="Incorrect password")
    
    access_token = create_token(data=user_info)
    refresh_token = create_token(data=user_info, token_type="refresh")
    if not access_token["token"]:
      raise HTTPException(status_code=433,detail="Unable to generate access token")
    if not refresh_token["token"]:
      raise HTTPException(status_code=434,detail="Unable to generate refresh token")
    
    insert_token_info(Id=user_info["id"],RefreshToken=refresh_token["token"])
    
    return {
      "id":user_info["id"],
      "username":user_info["username"],
      "fullname":user_info["fullname"],
      "access_token":access_token["token"],
      "expiry":access_token["expiry"]
    }
  except HTTPException:
    raise
  except Exception as e:
      raise HTTPException(status_code=500, detail=str(e))