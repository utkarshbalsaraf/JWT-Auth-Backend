from fastapi import APIRouter, HTTPException,Response
from pydantic import BaseModel
from services import insert_user
from dotenv import load_dotenv
from models.models import UserLoginRequest
from utils.login_utils import login
from fastapi.concurrency import run_in_threadpool

load_dotenv()

router = APIRouter()

@router.post("/login")
async def login_user(request: UserLoginRequest):
    try:
        result = await run_in_threadpool(
            login, request.username, request.password
        )
        return result    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
 