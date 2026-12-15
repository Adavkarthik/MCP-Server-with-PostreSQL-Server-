import sys,os
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent.parent))
from fastmcp import FastMCP


from src.backend.database import SessionLocal
from src.backend.models import user_model
from src.backend.logger import get_logger


log = get_logger(__name__)

mcp = FastMCP(name="PostgresSql MCP Server")

@mcp.tool(title="get_users")
def get_users():
    """
    Return all the users from users table.
    """
    log.info("SERVER REACHED")
    db = SessionLocal()
    try:
        users = db.query(user_model).all()
        log.info("DB SESSION CREATED")
        return [
            {
                "name":u.name,
                "email":u.email
            }
            for u in users
        ]
    finally:
        db.close() 
        log.info("DB SESSION CLOSED")


@mcp.tool(title="Inserting users")
def insert_users(name:str,email:str):

    """
    Inserting new users to the database.
    Eg :- Add a new user to the users table where name is John and email is john@gmail.com
    """
    log.info("------INSERTION STARTED--------")
    db= SessionLocal()
    try:
        new_user = user_model(name=name,email=email)
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return {"message":"new user added"}
    except Exception as e:
        db.rollback()
        log.error(f"ERROR WHILE ADDING USER {str(e)}") 
    finally:
        db.close()
        log.info("DB SESSION CLOSED")
        log.info("-----INSERTION ENDED------")



if __name__ == "__main__":
    mcp.run(transport="stdio")

    

