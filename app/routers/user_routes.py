from fastapi import FastAPI,HTTPException,Depends
from app.db import SessionMaker
from app import model
from app.schemas.user_schema import UserCreate,UserResponse,UserRead
from app.dependencies import get_current_user
from app.model import Auth
from app.schemas.auth_schema import AuthRegister, AuthLogin
from app.core.security import hash_password, verify_password, create_access_token
from app.services.user_service import create_user,get_user,list_users


# app=FastAPI()
# session_maker=SessionMaker()

def register_user_routes(app: FastAPI, session_maker: SessionMaker):
    @app.post("/users",response_model=UserResponse,tags=["User"])
    def create_user_route(customer_in:UserCreate):

        SessionLocal = session_maker.get_session()
        db = SessionLocal()

        try:
            user=create_user(db,customer_in)
            return user
        except ValueError as e:
            raise HTTPException(status_Code=400,detail=str(e))
        finally:
            db.close()

    @app.get("/users",response_model=UserResponse,tags=["User"])
    def get_user_route(name:str):
        SessionLocal = session_maker.get_session()
        db=SessionLocal()
        try:
            user=get_user(db,name)
            return user
        except ValueError as e:
            raise HTTPException(staus_code=400,detail=str(e))
        finally:
            db.close()

    @app.get("/allusers",response_model=list[UserRead],tags=["User"])
    def get_allusers(current_user=Depends(get_current_user)):
        SessionLocal=session_maker.get_session()
        db=SessionLocal()
        try:
            user=list_users(db)
            return user
        except ValueError as e:
            raise HTTPException(status_code=400,detail=str(e))
        finally:
            db.close()

