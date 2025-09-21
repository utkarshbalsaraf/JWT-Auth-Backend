from fastapi import APIRouter, HTTPException
from dotenv import load_dotenv
from models.models import TokenVerificationRequest
from utils.verify_tokens import verify_token
from services import check_refresh_token_exists, get_user_information_by_id
from utils.create_tokens import create_tokens
from utils.hash_token import verify_hashed_token
load_dotenv()

router = APIRouter()

@router.post("/refresh-token")
async def refresh_token(token:TokenVerificationRequest) -> dict:
  try:
    payload= verify_token(token=token.token,token_type="refresh")
    if not payload["valid"]:
      raise HTTPException(status_code=435,detail=f"Invalid token: {payload['reason']}")
    
    db_token=check_refresh_token_exists(Id=payload["payload"]["id"])
    verified_token=verify_hashed_token(plain_token=token.token, hashed_token=db_token["RefreshToken"])
    if not verified_token:
      raise HTTPException(status_code=436,detail="Refresh token does not exist or has been revoked")


    user_info= get_user_information_by_id(user_id=db_token["Id"])
    tokens_info=create_tokens(user_info=user_info)
  
    return {
      "access_token":tokens_info["access_token"],
      "refresh_token":tokens_info["refresh_token"],
      "access_token_expiry":tokens_info["access_token_expiry"]
    }
  except HTTPException:
    raise