from pydantic import BaseModel
from datetime import datetime


class TransactionBase(BaseModel):
    amount: float

class TransactionCreate(TransactionBase):
    user_id: int
    merchant_id: int


class TransactionRead(BaseModel):
    id: int
    user_id: int
    merchant_id: int
    amount: float
    fee_percentage: float
    status: str
    created_at: datetime

    class Config:
        from_attributes = True 
