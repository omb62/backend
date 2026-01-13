from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.story import StoryCreate, StoryOut
from app.crud import story as story_crud
from app.db.session import get_db

router = APIRouter()

@router.post("/", response_model=StoryOut)
async def create_story(
    payload: StoryCreate,
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await story_crud.create_story(
        db,
        user_id,
        payload.content,
        payload.visibility_status
    )

@router.get("/", response_model=list[StoryOut])
async def list_stories(db: AsyncSession = Depends(get_db)):
    return await story_crud.get_stories(db)
