from pydantic import BaseModel

class MerchantCreate(BaseModel):
    name:str
    fee_percentage:float

class MechantUpdate(BaseModel):
    fee_percenatge:float

class MerchantFeeUpdate(BaseModel):
    fee_percentage: float


class MerchantResponse(BaseModel):
    name:str
    fee_percentage:float

    class Config:
        from_attributes=True