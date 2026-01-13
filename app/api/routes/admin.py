from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.post import Post
from app.models.story import Story
from app.db.session import get_db

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.get("/posts")
async def all_posts(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Post))
    return result.scalars().all()

@router.get("/stories")
async def all_stories(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Story))
    return result.scalars().all()
