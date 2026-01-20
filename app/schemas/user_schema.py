from pydantic import BaseModel,EmailStr

class UserCreate(BaseModel):
    name:str
    email:EmailStr
    credit_limit:float  

class UserResponse(BaseModel):
    name:str
    credit_limit:float

class UserRead(BaseModel):
    name:str

    class Config:
        from_attributes=True