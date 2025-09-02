from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from . import db, models, schemas, security
from .security import get_db

router = APIRouter(prefix = '/users', tags = ['users'])

@router.post('/signup', response_model = schemas.UserOut)
def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):
    existing = db.query(models.User).filter(models.User.email == user.email ).first()
    if existing:
        raise HTTPException(status_code=400, detail='Email already registered')
    hashed_pw = security.hash_password(user.password)
    new_user = models.User(email=user.email, name=user.name, hashed_password= hashed_pw)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.post('/login', response_model = schemas.Token)
def login(req: schemas.LoginRequest, db:Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == req.email).first()
    if not user or not security.verify_password(req.password, user.hashed_password):
        raise HTTPException(status_code=401, detail='Invalid credentials')

    token = security.create_access_token({'sub': str(user.id)})
    return { "access_token": token, "token_type": "bearer"}




