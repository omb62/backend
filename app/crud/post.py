from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.post import Post

async def create_post(db: AsyncSession, user_id: int, content: str, visibility: str):
    post = Post(
        user_id=user_id,
        content=content,
        visibility_status=visibility
    )
    db.add(post)
    await db.commit()
    await db.refresh(post)
    return post

async def get_posts(db: AsyncSession):
    result = await db.execute(select(Post).where(Post.is_deleted == False))
    return result.scalars().all()
