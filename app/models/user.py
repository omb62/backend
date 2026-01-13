from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    JSON,
)
from datetime import datetime
from app.db.session import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    email = Column(String, unique=True, index=True, nullable=False)
    phone_number = Column(String, nullable=True)

    full_name = Column(String, nullable=True)
    national_id_number = Column(String, nullable=True)
    country = Column(String, default="MY")

    extracted_data = Column(JSON, nullable=True)
    id_image_path = Column(String, nullable=True)

    verification_status = Column(String, default="incomplete")
    is_verified = Column(Boolean, default=False)
    is_early_access_user = Column(Boolean, default=False)

    created_date = Column(DateTime, default=datetime.utcnow)
    updated_date = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    registration_date = Column(DateTime, nullable=True)
