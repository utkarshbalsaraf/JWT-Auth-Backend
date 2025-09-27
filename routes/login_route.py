from fastapi import APIRouter, HTTPException,Response
from services import insert_user
from dotenv import load_dotenv
from models.models import UserLoginRequest
from utils.login_utils import login
from fastapi.concurrency import run_in_threadpool

load_dotenv()

router = APIRouter()

@router.post("/login")
async def login_user(request: UserLoginRequest, response: Response) -> dict:
    try:
        result = await run_in_threadpool(
            login, request.username, request.password
        )
        
        response.set_cookie(
            key="refresh_token",
            value= result["refresh_token"],
            httponly=True,
            secure=False,
            samesite="strict",
            max_age=7 * 24 * 60 * 60,
        )
        response_data = {
            "id": result["id"],
            "username": result["username"],
            "fullname": result["fullname"],
            "access_token": result["access_token"],
            "access_token_expiry": result["access_token_expiry"]
        }
        return response_data
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
 