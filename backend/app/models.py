from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
from .db import Base

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique= True, index=True, nullable= False)
    name = Column (String, nullable= False)
    hashed_password = Column(String, nullable = False)


class Post(Base):

    __tablename__ = 'posts'

    id = Column(Integer, primary_key = True, index = True)
    title = Column(String, nullable=False)
    content = Column(Text, nullable = False)
    author_id = Column(Integer, ForeignKey('users.id', ondelete = 'CASCADE'))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone = True), onupdate=func.now())
    author = relationship('User')





