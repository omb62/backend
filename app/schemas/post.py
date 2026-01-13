from pydantic import BaseModel
from datetime import datetime

class PostCreate(BaseModel):
    content: str
    visibility_status: str = "public"

class PostOut(BaseModel):
    id: int
    user_id: int
    content: str
    datetime: datetime
    status: str
    visibility_status: str
    is_deleted: bool

    class Config:
        from_attributes = True
