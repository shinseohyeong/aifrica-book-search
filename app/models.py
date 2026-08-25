from sqlalchemy import Column, Integer, String

from .database import Base

class Book(Base):
  __tablename__ = "books"
  
  id= Column(Integer, primary_key=True)
  title= Column(String, nullable=False, index=True)
  author= Column(String)
  publisher= Column(String)
  category=Column(String)
  published_date=Column(String)
  isbn=Column(Integer)
  price=Column(Integer)
  stock=Column(Integer)