import math

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Book
from app.schema import BookListResponse

router = APIRouter(
  prefix='/books',
  tags=['books']
)

@router.get("", response_model=BookListResponse)
def search_books(
  keyword: str | None = Query(
    default=None,
    description="검색할 도서명"
  ),
  page: int=Query(
    default=1,
    ge=1,
    description="페이지번호"
  ),
  size: int=Query(
    default=10,
    ge=1,
    le=100,
    description="페이지당 결과 수"
  ),
  db: Session=Depends(get_db)
):
  query=db.query(Book)
  
  if keyword:
    query=query.filter(
      Book.title.contains(keyword)
    )
    
  total=query.count()
  
  offset=(page-1)*size
  
  books=(
    query
    .order_by(Book.id)
    .offset(offset)
    .limit(size)
    .all()
  )
  
  total_pages= math.ceil(total/size) if total >0 else 0
  
  return {
    "items": books,
    "page": page,
    "size":size,
    "total": total,
    "total_page":total_pages
  }