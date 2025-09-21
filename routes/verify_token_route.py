from fastapi import APIRouter, HTTPException
from dotenv import load_dotenv
from models.models import TokenVerificationRequest
from utils.verify_tokens import verify_token
load_dotenv()

router = APIRouter()

@router.post("/verify-token")
async def verify_access_token(token:TokenVerificationRequest) -> dict:
  try:
    payload= verify_token(token=token.token,token_type="access")
    if not payload["valid"]:
      raise HTTPException(status_code=435,detail=f"Invalid token: {payload['reason']}")
    return {
      "valid":True,
    }
  except HTTPException:
    raise