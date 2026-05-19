
from sqlalchemy import Column, Integer, String, Float, Boolean
from core.database import Base

class Product(Base):

    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    description = Column(String)
    price = Column(Float)
    stock = Column(Integer)
    liked = Column(Boolean, default=False)
    isCart = Column(Boolean, default=False)
   
