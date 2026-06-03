from sqlalchemy import Column, Integer, String, Enum, ForeignKey, Table
from sqlalchemy.orm import relationship
import enum
from database import Base

class ItemStatus(str, enum.Enum):
    disponible = "disponible"
    prestado = "prestado"
    perdido = "perdido"

class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    isbn = Column(String, unique=True, index=True, nullable=False)
    title = Column(String, index=True, nullable=False)
    description = Column(String)
    publication_year = Column(Integer)
    publisher = Column(String)
    categories = Column(String) 
    authors = Column(String) 
    
    items = relationship("Item", back_populates="book")

class Magazine(Base):
    __tablename__ = "magazines"

    id = Column(Integer, primary_key=True, index=True)
    issn = Column(String, unique=True, index=True)
    title = Column(String, index=True, nullable=False)
    issue_number = Column(Integer)
    publication_date = Column(String)
    
    items = relationship("Item", back_populates="magazine")

class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    barcode = Column(String, unique=True, index=True, nullable=False)
    location = Column(String)
    status = Column(Enum(ItemStatus), default=ItemStatus.disponible, nullable=False)
    
    book_id = Column(Integer, ForeignKey("books.id"), nullable=True)
    book = relationship("Book", back_populates="items")
    
    magazine_id = Column(Integer, ForeignKey("magazines.id"), nullable=True)
    magazine = relationship("Magazine", back_populates="items")
