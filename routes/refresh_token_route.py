from fastapi import APIRouter, HTTPException, Response, Request
from dotenv import load_dotenv
from utils.verify_tokens import verify_token
from services import check_refresh_token_exists, get_user_information_by_id
from utils.create_tokens import create_tokens
from utils.hash_token import verify_hashed_token
load_dotenv()

router = APIRouter()

@router.post("/refresh-token")
async def refresh_token(request: Request, response: Response) -> dict:
  try:
    token = request.cookies.get("refresh_token")
    print("request:", request.cookies)
    if token is None:
      raise HTTPException(status_code=437,detail="Refresh token is missing")
    
    payload= verify_token(token=token,token_type="refresh")
    if not payload["valid"]:
      raise HTTPException(status_code=438,detail=f"Invalid token: {payload['reason']}")
    
    db_token=check_refresh_token_exists(Id=payload["payload"]["id"])
    verified_token=verify_hashed_token(plain_token=token, hashed_token=db_token["RefreshToken"])
    if not verified_token:
      raise HTTPException(status_code=439,detail="Refresh token does not exist or has been revoked")


    user_info= get_user_information_by_id(user_id=db_token["Id"])
    tokens_info=create_tokens(user_info=user_info)
    
    response.set_cookie(
        key="refresh_token",
        value=tokens_info["refresh_token"],
        httponly=True,
        secure=False, 
        samesite="strict",
        max_age=7*24*60*60
    )
  
    return {
      "access_token":tokens_info["access_token"],
      "access_token_expiry":tokens_info["access_token_expiry"]
    }
  except HTTPException:
    raise