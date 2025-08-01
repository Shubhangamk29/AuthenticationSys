from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from models.users import User
from utils.auth import hash_password, verify_password, create_access_token
from config import get_session
from datetime import timedelta
from models.users import UserLoginRequest  


router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register")
def register(user: User, db: Session = Depends(get_session)):
    user.hashed_password = hash_password(user.hashed_password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"message": "User registered"}

@router.post("/login")
def login(request: UserLoginRequest, db: Session = Depends(get_session)):
    db_user = db.exec(select(User).where(User.username == request.username)).first()
    if not db_user or not verify_password(request.password, db_user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    token = create_access_token(
        {"sub": db_user.username, "role": db_user.role},
        timedelta(minutes=30)
    )
    return {"access_token": token, "token_type": "bearer"}
