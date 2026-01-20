from fastapi import FastAPI,HTTPException
from app.db import SessionMaker
from app import model
from app.schemas.merchant_schema import MechantUpdate,MerchantCreate,MerchantResponse,MerchantFeeUpdate
from app.services.merchant_service import create_merchant,list_merchants,update_fee

# app=FastAPI()
# session_maker=SessionMaker()

def register_merchant_routes(app: FastAPI, session_maker: SessionMaker):
    @app.post("/merchants",response_model=MerchantResponse,tags=["Merchant"])
    def create_merchant_route(merchant_in:MerchantCreate):
        SessionLocal=session_maker.get_session()
        db=SessionLocal()

        try:
            merchant=create_merchant(db,merchant_in)
            return merchant
        except ValueError as e:
            raise HTTPException(status_code=400,detail=str(e))
        finally:
            db.close()

    @app.get("/allmerchants",response_model=list[MerchantResponse],tags=["Merchant"])
    def get_allmerchants():
        SessionLocal=session_maker.get_session()
        db=SessionLocal()
        try:
            merchant=list_merchants(db)
            return merchant
        except ValueError as e:
            raise HTTPException(statuscode=400,detail=str(e))
        finally:
            db.close()

    @app.patch("/update-merchants",response_model=MerchantFeeUpdate,tags=["Merchant"])
    def rootupdate_fee(merchant_id:int,data:MerchantFeeUpdate):
        SessionLocal=session_maker.get_session()
        db=SessionLocal()
        try:
            merchant = update_fee(db, merchant_id, data.fee_percentage)
            return merchant
        except ValueError as e:
            raise HTTPException(status_code=400, detail=str(e))
        finally:
            db.close()

