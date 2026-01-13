from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.db.session import Base

class Story(Base):
    __tablename__ = "stories"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    content = Column(String)
    datetime = Column(DateTime, default=datetime.now(timezone.utc))
    status = Column(String, default="active")
    visibility_status = Column(String, default="public")
    is_deleted = Column(Boolean, default=False)
    
    user = relationship("User", back_populates="stories")
