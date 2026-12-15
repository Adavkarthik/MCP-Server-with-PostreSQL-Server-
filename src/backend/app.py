import os,sys
from pathlib import Path
import uvicorn
from fastapi import FastAPI,HTTPException,Depends
from sqlalchemy.orm import Session

sys.path.append(str(Path(__file__).parent.parent.parent))
from src.backend.routers import health,userinputs
from src.backend.logger import get_logger
from src.backend.dependencies import get_db
from src.backend.models import user_model
log = get_logger("application")


app = FastAPI(title="FastAPI Application")

@app.get("/health",response_model=health,status_code=200)
def health_check():
    log.info("Application is healthy!")
    return {"status":"Healthy"}

@app.get("/users")
def get_users(db:Session = Depends(get_db)):
    users = db.query(user_model).all()
    return users

@app.post("/insert_users")
def insert_users(data:userinputs,db:Session = Depends(get_db)):
    user_instance = user_model(
        name = data.name,
        email =data.email
    )
    try:
        db.add(user_instance)
        db.commit()
        db.refresh(user_instance)
        return {"message":"USer saved"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500,detail="Not created")
    finally:
        db.close()



uvicorn.run(app,host="0.0.0.0")


