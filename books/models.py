from sqlalchemy import  Column,Integer,String,Float

from database import Base

class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    author = Column(String, index=True,nullable=False)
    price = Column(Float, default=0.0)