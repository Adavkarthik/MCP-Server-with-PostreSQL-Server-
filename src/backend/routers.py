from pydantic import BaseModel,EmailStr


class health(BaseModel):
    status:str

class userinputs(BaseModel):
    name:str
    email:EmailStr

    