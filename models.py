from sqlalchemy import Integer, Column, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "user"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(255), unique=True, index=True)
    email = Column(String(255), unique=True, index=True)
    password = Column(Integer)
    posts = relationship("Posts", back_populates="owner")

class Posts(Base):
    __tablename__ = "posts"
    id = Column(Integer, primary_key=True, index=True)
    posts = Column(String(255))
    content = Column(String(255))
    user_id = Column(Integer, ForeignKey("user.id"))
    owner = relationship("Users", back_populates="posts")
