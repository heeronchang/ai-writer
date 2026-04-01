import logging
from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.user import User
from app.core.security import hash_password, verify_password, create_token

router = APIRouter()


class UserRegister(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=6)


@router.post("/register")
def register(user: UserRegister, db: Session = Depends(get_db)):
    user = User(username=user.username, password=hash_password(user.password))
    db.add(user)
    db.commit()
    return {"msg": "ok"}


class UserLogin(BaseModel):
    username: str
    password: str


@router.post("/login")
def login(userlogin: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == userlogin.username,
                                 User.status == 1,
                                 User.deleted_at.is_(None)
                                 ).first()

    logging.info(user)

    if not user or not verify_password(userlogin.password, user.password):
        return {"msg": "invalid"}

    token = create_token(user.id)
    return {"msg": token}
