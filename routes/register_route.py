from fastapi import APIRouter, HTTPException,Response
from pydantic import BaseModel
from services import check_username_exists, insert_user
from dotenv import load_dotenv
from models.models import UserRegistrationRequest
load_dotenv()

router = APIRouter()

@router.post("/register")
async def register_user(request: UserRegistrationRequest):
    try:
        exist = check_username_exists(username=request.username)
        if exist:
            raise HTTPException(status_code=430, detail="Username already exists")
        user_id = insert_user(fullname=request.fullname, username=request.username, password=request.password)
        return Response(status_code=201,content="Success")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    