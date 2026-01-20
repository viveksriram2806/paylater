from fastapi import FastAPI,HTTPException
from app.db import SessionMaker
from app import model
from app.schemas.payback_schema import PaybackCreate,PaybackResponse,GetPayback
from app.services.payback_service import repay_amount,get_payback,get_paybacks_by_user

def register_payback_routes(app:FastAPI,session_maker:SessionMaker):   
    @app.post("/paybacks", response_model=PaybackResponse, tags=["Payback"])
    def create_payback_route(payback_in: PaybackCreate):
        SessionLocal = session_maker.get_session()
        db = SessionLocal()

        try:
            payback = repay_amount(
                db=db,
                user_id=payback_in.user_id,
                amount=payback_in.amount
            )
            return payback
        finally:
            db.close()

    @app.get("/get-payback/{payback_id}",response_model=GetPayback,tags=["Payback"])
    def get_payback_route(payback_id: int):
        SessionLocal = session_maker.get_session()
        db = SessionLocal()

        try:
            payback = get_payback(db=db, payback_id=payback_id)
            if not payback:
                raise HTTPException(status_code=404, detail="Payback not found")
            return payback
        finally:
            db.close()

    @app.get("/users/{user_id}/paybacks",response_model=list[GetPayback],tags=["Payback"])
    def get_user_paybacks_route(user_id: int):
        SessionLocal = session_maker.get_session()
        db = SessionLocal()

        try:
            return get_paybacks_by_user(db=db, user_id=user_id)
        finally:
            db.close()
