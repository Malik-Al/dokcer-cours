from pydantic import BaseModel

class CreateUserRequest(BaseModel):
    name: str
    email: str
    age: int


class CreateUserResponse(BaseModel):
    id: int  
    name: str
    email: str
    age: int
    message: str  


    
class UserResponse(BaseModel):
    user: CreateUserResponse
    info: dict