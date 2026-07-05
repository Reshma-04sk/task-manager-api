import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from user_models import User
from user_schemas import UserCreate, UserResponse, Token, ChangePassword
from auth import hash_password, verify_password, create_access_token, verify_token
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=UserResponse)
def register(user: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.username == user.username).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already exists")
    existing_email = db.query(User).filter(User.email == user.email).first()
    if existing_email:
        raise HTTPException(status_code=400, detail="Email already exists")
    new_user = User(
        username=user.username,
        email=user.email,
        password=hash_password(user.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.post("/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == form_data.username).first()
    if not user or not verify_password(form_data.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token(data={"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}

@router.put("/change-password")
def change_password(data: ChangePassword, db: Session = Depends(get_db), current_user: str = Depends(verify_token)):
    user = db.query(User).filter(User.username == current_user).first()
    if not verify_password(data.current_password, user.password):
        raise HTTPException(status_code=400, detail="Current password is incorrect")
    user.password = hash_password(data.new_password)
    db.commit()
    return {"message": "Password changed successfully"}

@router.delete("/delete-account")
def delete_account(db: Session = Depends(get_db), current_user: str = Depends(verify_token)):
    user = db.query(User).filter(User.username == current_user).first()
    db.query(__import__('models').Task).filter(__import__('models').Task.user_id == user.id).delete()
    db.delete(user)
    db.commit()
    return {"message": "Account deleted successfully"}