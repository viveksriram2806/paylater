from pydantic import BaseModel
from datetime import datetime

class PaybackCreate(BaseModel):
    user_id:int
    amount:float

class PaybackResponse(BaseModel):
    user_name: str
    remaining_dues: float
    message: str | None = None

class GetPayback(BaseModel):
    id: int
    user_id: int
    amount: float
    created_at: datetime
  

    class Config:
        from_attributes = True
