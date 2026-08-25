from fastapi import FastAPI

from app.routers.books import router as books_router

app=FastAPI(
  title="aifrica book search api",
  description="도서검색 서비스",
  version='1.0.0'
)

app.include_router(books_router)

@app.get("/")
def root():
  return {
    "message" : "book search api"
  }