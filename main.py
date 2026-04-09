from books.urls import router as books_router
from database import SessionLocal, engine, Base

from fastapi import FastAPI


app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(books_router )