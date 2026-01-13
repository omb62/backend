from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from datetime import datetime
from app.models.user import User


async def get_user_by_email(db: AsyncSession, email: str):
    result = await db.execute(select(User).where(User.email == email))
    return result.scalars().first()


async def register_user(
    db: AsyncSession,
    email: str,
    phone_number: str | None,
    full_name: str | None,
    is_early_access: bool = False,
):
    user = User(
        email=email,
        phone_number=phone_number,
        full_name=full_name,
        is_early_access_user=is_early_access,
        registration_date=datetime.utcnow(),
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user


async def get_or_create_user(db: AsyncSession, email: str):
    result = await db.execute(select(User).where(User.email == email))
    user = result.scalars().first()

    if not user:
        user = User(email=email)
        db.add(user)
        await db.commit()
        await db.refresh(user)

    return user


async def update_profile(
    db: AsyncSession,
    user: User,
    data: dict,
):
    for k, v in data.items():
        setattr(user, k, v)

    await db.commit()
    await db.refresh(user)
    return user


async def save_extracted_data(
    db: AsyncSession,
    user: User,
    extracted: dict,
    image_path: str,
):
    user.extracted_data = extracted
    user.id_image_path = image_path
    user.verification_status = "pending"

    await db.commit()
    await db.refresh(user)
    return user
