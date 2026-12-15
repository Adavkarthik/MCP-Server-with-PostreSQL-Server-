import sys,os
from pathlib import Path

from sqlalchemy import String,Column,Integer,DateTime
from sqlalchemy.sql import func
sys.path.append(str(Path(__file__).parent.parent.parent))


from src.backend.database import Base,engine
from src.backend.models import user_model

Base.metadata.create_all(bind=engine)

