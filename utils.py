from jose import jwt, JWTError
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
import models
from database import get_db

SECRET_KEY = "MittalTheGreat"
ALGORITHM = "HS256"
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def createToken(user_id:int):
    return jwt.encode({"user_id":user_id},SECRET_KEY,algorithm=ALGORITHM)

def get_current_user(token:str = Depends(oauth2_scheme), db:Session = Depends(get_db)):
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        userId = payload.get("user_id")
        if not userId:
            raise HTTPException(status_code=401,detail="Invalid Token")
        user = db.query(models.User).filter(models.User.id==userId).first()
        if not user:
            raise HTTPException(status_code=401,detail="Invalid User")
        return user
    except JWTError:
        raise HTTPException(status_code=401,detail="Invalid Token")