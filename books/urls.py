from fastapi import APIRouter, Depends, HTTPException
from database import SessionLocal, engine, Base, get_db 
from . import schemas, crud
from .schemas import BookCreate, BookOut
from sqlalchemy.orm import Session

router = APIRouter(prefix="/books",)


@router.post("/book_create",response_model=schemas.BookOut)
def create_book(data: BookCreate, db:Session = Depends(get_db)):
    return crud.book_create(db, data)




@router.get("/get_book",response_model=list[schemas.BookOut])
def book_all (db:Session = Depends(get_db)):
    return crud.get_book(db)


@router.get("/get_book_by_id/{book_id}",response_model=schemas.BookOut)
def book_by_id(book_id: int, db:Session = Depends(get_db)):
    book = crud.get_book_by_id(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@router.put("/update_book/{book_id}",response_model=schemas.BookOut)
def update_book(book_id: int, data: schemas.BookUpdate, db:Session = Depends(get_db)):
    book = crud.update_book(db, book_id, data)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book



@router.delete("/delete_book/{book_id}",response_model=schemas.BookOut)
def delete_book(book_id: int, db:Session = Depends(get_db)):
    book = crud.delete_book(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    return book














