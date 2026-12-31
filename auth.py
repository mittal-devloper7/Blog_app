from fastapi import APIRouter,HTTPException,Depends
from sqlalchemy.orm import Session
import schemas,models,utils
from database import get_db
from werkzeug.security import generate_password_hash, check_password_hash

router = APIRouter(tags=["Authentication"])

@router.post("/signup",response_model=schemas.UserLogOut)
def signup(user:schemas.UserCreate,db:Session = Depends(get_db)):
    existing_user = db.query(models.User).filter(models.User.email==user.email).first()
    if not existing_user:
        raise HTTPException(status_code=401,detail="Invalid User")
    hashed_password = generate_password_hash(user.password)

    newUser = models.User(
        username=user.username,
        email = user.email,
        password=hashed_password
    )

    db.add(newUser)
    db.commit()
    db.refresh(newUser)
    return newUser

@router.post("/login")
def login(user:schemas.UserLogin,db:Session = Depends(get_db)):
    existing_user = db.query(models.User).filter(models.User.email==user.email).first()
    if not existing_user:
         raise HTTPException(status_code=400,detail="Invalid Email or Password")

    