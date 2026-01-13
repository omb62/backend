from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.story import Story

async def create_story(db: AsyncSession, user_id: int, content: str, visibility: str):
    story = Story(
        user_id=user_id,
        content=content,
        visibility_status=visibility
    )
    db.add(story)
    await db.commit()
    await db.refresh(story)
    return story

async def get_stories(db: AsyncSession):
    result = await db.execute(select(Story).where(Story.is_deleted == False))
    return result.scalars().all()
