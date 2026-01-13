from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.post import PostCreate, PostOut
from app.crud import post as post_crud
from app.db.session import get_db

router = APIRouter()

@router.post("/", response_model=PostOut)
async def create_post(
    payload: PostCreate,
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await post_crud.create_post(
        db,
        user_id,
        payload.content,
        payload.visibility_status
    )

@router.get("/", response_model=list[PostOut])
async def list_posts(db: AsyncSession = Depends(get_db)):
    return await post_crud.get_posts(db)
