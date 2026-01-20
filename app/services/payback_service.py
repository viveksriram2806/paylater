from sqlalchemy.orm import Session
from fastapi import HTTPException
from app import model
from app.model import User,Transaction,Payback
from sqlalchemy.sql import func
from app.schemas.payback_schema import PaybackCreate,PaybackResponse


def repay_amount(db: Session, user_id: int, amount: float):

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    total_tx = (
        db.query(func.sum(Transaction.amount))
        .filter(
            Transaction.user_id == user.id,
            Transaction.status == "success"
        )
        .scalar()
    ) or 0.0

    total_paybacks = (
        db.query(func.sum(Payback.amount))
        .filter(Payback.user_id == user.id)
        .scalar()
    ) or 0.0

    dues = total_tx - total_paybacks

    if dues <= 0:
        raise HTTPException(status_code=400, detail="No dues to repay")

    if amount > dues:
        raise HTTPException(status_code=400, detail="Amount exceeds dues")

  
    user.credit_limit += amount   

    payback = Payback(
        user_id=user.id,
        amount=amount
    )

    db.add(payback) 
    db.commit()
    db.refresh(payback)

    return {
        "user_name": user.name,
        "credit_limit": float(user.credit_limit),
        "remaining_dues": float(dues - amount),
        "available_credit": float(user.credit_limit)
    }


def get_payback(db: Session, payback_id: int):
    return db.query(Payback).filter(Payback.id == payback_id).first()

def get_paybacks_by_user(db: Session, user_id: int):
    return db.query(Payback).filter(Payback.user_id == user_id).all()