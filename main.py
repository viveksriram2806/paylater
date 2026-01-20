from fastapi import FastAPI,HTTPException,Depends
from fastapi.security import OAuth2PasswordRequestForm
from app.db import SessionMaker
from app import model
from app.routers.user_routes import register_user_routes
from app.routers.merchant_routes import register_merchant_routes
from app.routers.transaction_routes import register_transaction_routes
from app.routers.payback_routes import register_payback_routes
from app.model import Auth
from app.schemas.auth_schema import AuthRegister, AuthLogin
from app.core.security import hash_password, verify_password, create_access_token
from app.dependencies  import get_current_user,OAuth2PasswordBearer,oauth2_scheme

apps=FastAPI(title="PayLater Backend System",
    description="A complete backend for PayLater service with customer, merchant, and transaction modules.",
    version="1.0.0")
session_maker=SessionMaker()

USER=register_user_routes(apps,session_maker)
MERCHANT=register_merchant_routes(apps,session_maker)
TRANSACTION=register_transaction_routes(apps,session_maker)
PAYBACK=register_payback_routes(apps,session_maker)



@apps.post("/register",tags=["AUTH"])
def register(payload: AuthRegister):
    session_maker = SessionMaker()
    SessionLocal = session_maker.get_session()
    db = SessionLocal()

    auth = Auth(
        user_id=payload.user_id,
        email=payload.email,
        password_hash=hash_password(payload.password)
    )

    db.add(auth)
    db.commit()
    db.refresh(auth)
    db.close()

    return {
        "message": "Auth user registered successfully",
        "user_id": payload.user_id
    }

@apps.post("/login",tags=["AUTH"])
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    session_maker = SessionMaker()
    SessionLocal = session_maker.get_session()
    db = SessionLocal()

    auth = db.query(Auth).filter(Auth.email == form_data.username).first()

    if not auth or not verify_password(form_data.password, auth.password_hash):
        db.close()
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"user_id": auth.user_id})
    db.close()

    return {
        "access_token": token,
        "token_type": "bearer"
    }
 
    
@apps.get("/protected",tags=["AUTH"])
def protected(current_user=Depends(get_current_user)):
    return {
            "message": "Access granted",
            "user_id": current_user.id
    }