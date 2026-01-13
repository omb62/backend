from pydantic import BaseModel
from datetime import datetime

class StoryCreate(BaseModel):
    content: str
    visibility_status: str = "public"

class StoryOut(BaseModel):
    id: int
    user_id: int
    content: str
    datetime: datetime
    status: str
    visibility_status: str
    is_deleted: bool

    class Config:
        from_attributes = True
