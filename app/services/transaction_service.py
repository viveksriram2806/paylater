from sqlalchemy.orm import Session
from app import model
from app.db import SessionMaker
from app.schemas.transaction_schema import TransactionCreate



def create_transaction(db: Session, tx_in: TransactionCreate):

    user = db.query(model.User).filter(model.User.id == tx_in.user_id).first()
    if not user:
        raise ValueError("User not found")

    merchant = (
        db.query(model.Merchant)
        .filter(model.Merchant.id == tx_in.merchant_id)
        .first()
    )
    if not merchant:
        raise ValueError("Merchant not found")

    if user.credit_limit < tx_in.amount:
        raise ValueError("Insufficient credit limit")

    fee_percentage = merchant.fee_percentage

    user.credit_limit -= tx_in.amount

    new_tx = model.Transaction(
        user_id=user.id,
        merchant_id=merchant.id,
        amount=tx_in.amount,
        fee_percentage=fee_percentage,
        status="success",
    )

    db.add(new_tx)
    db.commit()
    db.refresh(new_tx)
    return new_tx


def get_transaction(db: Session, tx_id: int):
    return db.query(model.Transaction).filter(model.Transaction.id==tx_id).first()

def list_transactions(db:Session):
    return db.query(model.Transaction).all()