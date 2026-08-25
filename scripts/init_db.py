import pandas as pd

from app.database import Base, engine, SessionLocal
from app.models import Book

CSV_PATH="data/books.csv"

def init_db():
  Base.metadata.create_all(bind=engine)
  
  db=SessionLocal()
  
  try:
    existing_count= db.query(Book).count()
    
    if existing_count > 0:
      print(f"database already contains {existing_count} books")
      return
    
    df= pd.read_csv(CSV_PATH)
    
    books= df.to_dict(orient='records')
    
    db.bulk_insert_mappings(Book, books)
    db.commit()
    
    print(f'inserted {len(books)}books')
    
  finally:
    db.close()
    
if __name__=="__main__":
  init_db()