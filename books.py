
from dataclasses import dataclass
from typing import Optional

from fastapi import FastAPI, HTTPException, Path, Query
from pydantic import BaseModel, ConfigDict, Field
from starlette import status

app = FastAPI()


@dataclass
class Book:
    id: int
    title: str
    author: str
    description: str
    rating: int
    published_date: int


class BookRequest(BaseModel):
    id: Optional[int] = Field(description='The ID of the book')
    title: str = Field(description='The title of the book', min_length=3)
    author: str = Field(description='The author of the book', min_length=3)
    description: str = Field(description='The description of the book', min_length=3)
    rating: int = Field(description='The rating of the book', ge=1, le=5)
    published_date: int = Field(description='The published date of the book', ge=1999, le=2031)

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "title": "The Great Gatsby",
                "author": "F. Scott Fitzgerald",
                "description": "A novel set in the Roaring Twenties.",
                "rating": 5,
                "published_date": 1991
            }
        }
    )

BOOKS = [
    Book(1, 'Computer Science Pro', 'codingwithroby', 'A very nice book!', 5, 2020),
    Book(2, 'Be Fast with FastAPI', 'codingwithroby', 'A great book!', 5, 2021),
    Book(3, 'Master Endpoints', 'codingwithroby', 'A awesome book!', 5, 2022),
    Book(4, 'HP1', 'Author 1', 'Book Description', 2, 2019),
    Book(5, 'HP2', 'Author 2', 'Book Description', 3, 2021),
    Book(6, 'HP3', 'Author 3', 'Book Description', 1, 2017)
]


def get_max_book_id():
    return BOOKS[-1].id + 1 if BOOKS else 1


@app.get("/books", status_code=status.HTTP_200_OK)
async def get_all_books():
    return BOOKS


@app.get("/books/{book_id}", status_code=status.HTTP_200_OK)
async def read_book(book_id: int = Path(gt=0)):
    for book in BOOKS:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")


@app.get("/books/", status_code=status.HTTP_200_OK)
async def read_book_by_rating(rating: int = Query(..., ge=1, le=5)):
    return [book for book in BOOKS if book.rating == rating]

@app.get("/books/publish/", status_code=status.HTTP_200_OK)
async def read_book_by_published_date(published_date: int = Query(..., ge=1999, le=2031)):
    return [book for book in BOOKS if book.published_date == published_date]


@app.post("/create-book", status_code=status.HTTP_201_CREATED)
async def create_book(book_request: BookRequest):
    new_book = Book(id_=get_max_book_id(), **book_request.model_dump())
    BOOKS.append(new_book)


@app.put("/books/updated_book/", status_code=status.HTTP_204_NO_CONTENT)
async def update_book(book: BookRequest):
    for index, _ in enumerate(BOOKS):
        if BOOKS[index].id == book.id:
            BOOKS[index] = book
            return {"message": "Book updated successfully"}
    raise HTTPException(status_code=404, detail="Book not found")


@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int = Path(gt=0)):
    for index, _ in enumerate(BOOKS):
        if BOOKS[index].id == book_id:
            del BOOKS[index]
            return {"message": "Book deleted successfully"}
    raise HTTPException(status_code=404, detail="Book not found")
