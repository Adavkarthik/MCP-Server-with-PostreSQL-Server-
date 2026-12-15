import os,sys
from pathlib import Path
import uvicorn
from fastapi import FastAPI,HTTPException

sys.path.append(str(Path(__file__).parent.parent.parent))
from src.backend.database import SessionLocal

def get_db():
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        print("Connection error")
        raise  
    finally:
        db.close()


