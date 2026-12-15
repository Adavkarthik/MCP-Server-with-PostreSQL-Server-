import sys,os
from pathlib import Path

from sqlalchemy import String,Column,Integer,DateTime
from sqlalchemy.sql import func
sys.path.append(str(Path(__file__).parent.parent.parent))

from src.backend.database import Base


class user_model(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    created_at = Column(DateTime, server_default=func.now())