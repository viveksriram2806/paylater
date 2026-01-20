from pydantic import BaseModel

class AuthRegister(BaseModel):
    user_id: int
    email: str
    password: str


class AuthLogin(BaseModel):
    email: str
    password: str
