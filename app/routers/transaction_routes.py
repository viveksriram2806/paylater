from fastapi import FastAPI,HTTPException,Depends
from app.db import SessionMaker
from app import model
from app.services.transaction_service import create_transaction,get_transaction,list_transactions
from app.model import Auth
from app.schemas.auth_schema import AuthRegister, AuthLogin
from app.core.security import hash_password, verify_password, create_access_token
from app.schemas.transaction_schema import TransactionCreate,TransactionBase,TransactionRead

def register_transaction_routes(app:FastAPI,session_maker:SessionMaker):
    @app.post("/transactions",response_model=TransactionRead,tags=["Transactions"])
    def create_transaction_route(transaction_in:TransactionCreate):
        sessionlocal=session_maker.get_session()
        db=sessionlocal()
        try:
            transaction=create_transaction(db,transaction_in)
            return transaction
        except ValueError as e:
            raise HTTPException(status_code=400,details=str(e))
        finally:
            db.close()

    @app.get("/transactions/{tx_id}", response_model=TransactionRead, tags=["Transactions"])
    def get_transaction_route(tx_id: int):
        sessionlocal = session_maker.get_session()
        db=sessionlocal()

        try:
            transaction = get_transaction(db,tx_id)
            if not transaction:
                raise HTTPException(status_code=404, detail="Transaction not found")
            return transaction
        finally:
            db.close()

    @app.get("/transactions",response_model=list[TransactionRead],tags=["Transactions"])
    def get_alltransactions_route():
        sessionlocal=session_maker.get_session()
        db=sessionlocal()

        try:
            transactions=list_transactions(db)
            return transactions
        finally:
            db.close()
        



    