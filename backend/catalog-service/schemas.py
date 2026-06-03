from pydantic import BaseModel
from typing import Optional, List
from models import ItemStatus

class ItemBase(BaseModel):
    barcode: str
    location: str
    status: Optional[ItemStatus] = ItemStatus.disponible

class ItemCreate(ItemBase):
    book_id: Optional[int] = None
    magazine_id: Optional[int] = None

class ItemResponse(ItemBase):
    id: int
    book_id: Optional[int]
    magazine_id: Optional[int]
    
    class Config:
        from_attributes = True

class BookBase(BaseModel):
    isbn: str
    title: str
    description: Optional[str] = None
    publication_year: Optional[int] = None
    publisher: Optional[str] = None
    categories: Optional[str] = None
    authors: Optional[str] = None

class BookCreate(BookBase):
    pass

class BookResponse(BookBase):
    id: int
    items: List[ItemResponse] = []
    
    class Config:
        from_attributes = True

class MagazineBase(BaseModel):
    issn: Optional[str] = None
    title: str
    issue_number: Optional[int] = None
    publication_date: Optional[str] = None

class MagazineCreate(MagazineBase):
    pass

class MagazineResponse(MagazineBase):
    id: int
    items: List[ItemResponse] = []

    class Config:
        from_attributes = True
