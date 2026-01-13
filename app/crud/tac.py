import random
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from datetime import datetime, timezone
from app.models.tac import TAC

def generate_tac():
    return str(random.randint(100000, 999999))

async def create_tac(db: AsyncSession, email: str):
    code = generate_tac()
    tac = TAC(user_email=email, code=code)
    db.add(tac)
    await db.commit()
    return code

async def verify_tac(db: AsyncSession, email: str, code: str):
    result = await db.execute(
        select(TAC).where(
            TAC.user_email == email,
            TAC.code == code,
            TAC.expires_at > datetime.now(timezone.utc)
        )
    )
    return result.scalars().first()
