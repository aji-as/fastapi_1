from pydantic import BaseModel, ConfigDict
from typing import Optional


class Blog(BaseModel):
    title : str
    body : str
    published: Optional[bool] = None


class BlogResponse(BaseModel):
    title: str
    body: str

    model_config = ConfigDict(from_attributes=True)
    
class User(BaseModel):
    name : str 
    email : str
    password : str 
    
    
