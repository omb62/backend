from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime, timedelta, timezone
from app.db.session import Base

class TAC(Base):
    __tablename__ = "tacs"

    id = Column(Integer, primary_key=True, index=True)
    user_email = Column(String, nullable=False)
    code = Column(String, nullable=False)
    expires_at = Column(DateTime, default=lambda: datetime.now(timezone.utc) + timedelta(minutes=5))
