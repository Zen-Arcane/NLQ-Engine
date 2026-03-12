from pydantic import BaseModel
from uuid import UUID

class UserRequest(BaseModel):
    username:str
    password:str

class UserQuery(BaseModel):
    query: str
    conversation_id: UUID


class UserRegister(BaseModel):
    username:str
    password:str
    role:str
    email : str
    name: str



     