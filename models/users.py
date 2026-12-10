
from pydantic import BaseModel
class  User(BaseModel):
    id: int | None=None
    email:str 
class Userinput(User):
    password: str 