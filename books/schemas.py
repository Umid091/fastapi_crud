from pydantic import BaseModel, Field

class BookBase(BaseModel):
    title: str
    author: str
    price: float = Field(gt=1, lt=100) 

class BookCreate(BookBase):
    pass

class BookUpdate(BookBase):
    pass

class BookOut(BookBase):
    id: int

    class Config:
        from_attributes = True 