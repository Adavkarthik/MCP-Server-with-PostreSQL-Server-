import psycopg2
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from sqlalchemy import select

DATABSE_URL = "postgresql+psycopg2://postgres:user@localhost:5432/fastapi"


engine = create_engine(
    url=DATABSE_URL,
    pool_size=10
)

SessionLocal = sessionmaker(bind=engine,autoflush=False,expire_on_commit=False)

Base =declarative_base()


        