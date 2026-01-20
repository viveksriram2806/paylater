from sqlalchemy.orm import Session
from app import model
from app.schemas.user_schema import UserCreate


def create_user(db: Session, user_in: UserCreate):
    user = db.query(model.User).filter(model.User.name == user_in.name).first()
    if user:
        raise ValueError("User already exists") 

    new_user = model.User(
        name=user_in.name,
        email=user_in.email,
        credit_limit=user_in.credit_limit,
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def get_user(db: Session, name: str):
    return db.query(model.User).filter(model.User.name == name).first()


def list_users(db: Session):
    return db.query(model.User).all()
