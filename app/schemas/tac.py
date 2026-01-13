from pydantic import BaseModel, EmailStr

class TACRequest(BaseModel):
    email: EmailStr

class TACVerify(BaseModel):
    email: EmailStr
    code: str
