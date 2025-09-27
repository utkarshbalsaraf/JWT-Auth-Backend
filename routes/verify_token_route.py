from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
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
      raise HTTPException(status_code=436,detail={"message": f"{payload['reason']}", "valid":False})
    return {"valid": True, "message": "Token is valid"}
  except HTTPException:
    raise