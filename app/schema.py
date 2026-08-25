from pydantic import BaseModel

class BookResponse(BaseModel):
  id:int
  title:str
  author: str | None = None
  publisher : str | None = None
  category: str | None = None
  published_date : str | None = None
  isbn : int | None = None
  price: int | None = None
  stock : int | None = None
  
  class Config:
    from_attributes =True
    
class BookListResponse(BaseModel):
  items: list[BookResponse]
  page: int
  size: int
  total: int
  total_page: int
  