from sqlalchemy import (Column,Integer,VARCHAR,FLOAT,ForeignKey,DateTime,Boolean,String)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from sqlalchemy.ext.declarative import declarative_base

Base=declarative_base()


class User(Base):
    __tablename__='Users'
    id=Column(Integer,primary_key=True,autoincrement=True)
    name=Column(VARCHAR(100),unique=True,nullable=False)
    email=Column(VARCHAR(100),unique=True,nullable=False)
    credit_limit=Column(FLOAT,nullable=False)
    created_at=Column(DateTime,server_default=func.now())

    transactions=relationship("Transaction",back_populates="user")
    paybacks=relationship("Payback",back_populates="user")
    

class Merchant(Base):
    __tablename__='Merchants'
    id=Column(Integer,primary_key=True,autoincrement=True)
    name=Column(VARCHAR(100),nullable=False,unique=True)
    fee_percentage=Column(FLOAT,nullable=False)
    
    created_at=Column(DateTime,server_default=func.now())

    transactions=relationship("Transaction",back_populates="merchant")


class Transaction(Base):
    __tablename__='Transactions'
    id=Column(Integer,primary_key=True,autoincrement=True)
    user_id=Column(Integer,ForeignKey("Users.id"),nullable=False)
    merchant_id=Column(Integer,ForeignKey("Merchants.id"),nullable=False)
    amount=Column(FLOAT,nullable=False)
    fee_percentage=Column(FLOAT,nullable=False)
    status=Column(VARCHAR(100),nullable=False,default="success")
    created_at=Column(DateTime,server_default=func.now())

    user=relationship("User",back_populates="transactions")
    merchant=relationship("Merchant",back_populates="transactions")

class Payback(Base):
    __tablename__="Paybacks"
    id=Column(Integer,primary_key=True,autoincrement=True)
    user_id=Column(Integer,ForeignKey("Users.id"),nullable=False)
    amount=Column(FLOAT,nullable=False) 
    created_at=Column(DateTime,server_default=func.now())

    user=relationship("User",back_populates="paybacks")

class Auth(Base):
    __tablename__ = "auth"

    id = Column(Integer, primary_key=True, autoincrement=True)

    user_id = Column(Integer, ForeignKey("Users.id"), nullable=False, unique=True)
    email = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)

    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())
