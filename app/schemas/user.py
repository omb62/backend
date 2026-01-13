from pydantic import BaseModel, EmailStr
from typing import Optional, Dict
from datetime import datetime

class UserOut(BaseModel):
    id: int
    email: EmailStr
    phone_number: Optional[str]
    full_name: Optional[str]
    national_id_number: Optional[str]
    country: str

    verification_status: str
    is_verified: bool
    is_early_access_user: bool

    extracted_data: Optional[Dict]

    created_date: datetime
    updated_date: datetime
    registration_date: Optional[datetime]

    class Config:
        from_attributes = True


class UserRegister(BaseModel):
    email: EmailStr
    phone_number: Optional[str]
    full_name: Optional[str]
    recaptcha_token: str


class UserProfileUpdate(BaseModel):
    full_name: Optional[str]
    national_id_number: Optional[str]
    country: Optional[str] = "MY"
