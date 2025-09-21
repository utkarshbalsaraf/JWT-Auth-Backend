from pydantic import BaseModel

class UserRegistrationRequest(BaseModel):
    fullname: str
    username: str
    password: str
    
class UserLoginRequest(BaseModel):
    username: str
    password: str
    
class TokenVerificationRequest(BaseModel):
    token: str