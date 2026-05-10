
from typing import Optional

from fastapi import Body, FastAPI

BOOKS = [
    {'title': 'Title One', 'author': 'Author One', 'category': 'science'},
    {'title': 'Title Two', 'author': 'Author Two', 'category': 'science'},
    {'title': 'Title Three', 'author': 'Author Three', 'category': 'history'},
    {'title': 'Title Four', 'author': 'Author Four', 'category': 'math'},
    {'title': 'Title Five', 'author': 'Author Five', 'category': 'math'},
    {'title': 'Title Six', 'author': 'Author Two', 'category': 'math'}
]

# {"title": "Title Six", "author": "Author Two", "category": "math"}
# {"title": "Title Seven", "author": "Author Two", "category": "history"}

app = FastAPI()

@app.get("/books")
async def read_all_books()  -> list[dict]:
    return BOOKS

@app.get("/books/")
async def read_categoryby_query(category: str) -> list[dict]:
    return [book for book in BOOKS if book['category'].casefold() == category.casefold()]

@app.get("/books/{book_title}")
async def read_book(book_title: str) -> dict | None:
    return next((book for book in BOOKS if book['title'].casefold() == book_title.casefold()), None)

@app.get("/books/{author_title}/")
async def read_author_query_category(author_title: str,
                                     category: Optional[str | None] = None) -> list[dict]:
    if category:
        return [book for book in BOOKS if book['author'].casefold() == author_title.casefold()
                                and book['category'].casefold() == category.casefold()]
    return [book for book in BOOKS if book['author'].casefold() == author_title.casefold()]

@app.post("/books/create_book")
async def create_book(book: dict = Body(...)) -> None:
    BOOKS.append(book)

@app.put("/books/update_book")
async def update_book(updated_book: dict = Body(...)) -> None:
    for index, book in enumerate(BOOKS):
        if book['title'].casefold() == updated_book['title'].casefold():
            BOOKS[index] = updated_book

@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title: str) -> None:
    for index, book in enumerate(BOOKS):
        if book['title'].casefold() == book_title.casefold():
            BOOKS.pop(index)
            break
