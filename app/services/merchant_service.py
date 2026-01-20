from sqlalchemy.orm import Session
from app import model
from app.schemas.merchant_schema import MerchantCreate
def create_merchant(db: Session, merchant_in:MerchantCreate):
    merchant=db.query(model.Merchant).filter(model.Merchant.name==merchant_in.name).first()
    new_merchant = model.Merchant(name=merchant_in.name, fee_percentage=merchant_in.fee_percentage)
    db.add(new_merchant)
    db.commit()
    db.refresh(new_merchant)
    return new_merchant


def list_merchants(db: Session):
    return db.query(model.Merchant).all()

def update_fee(db:Session,merchant_id:float,new_fee:int):
    merchant = db.query(model.Merchant).filter(model.Merchant.id == merchant_id).first()
    merchant.fee_percentage=new_fee

    db.commit()
    db.refresh(merchant)

    return merchant
