from fastapi import FastAPI, Query
from pydantic import BaseModel
import asyncio

app = FastAPI()


class Book(BaseModel):
    title: str
    author: str
    genre: str
py


books = []



@app.get("/")
async def home():
    available_books = [b for b in books if b["available"]]
    return {
        "message": "Library API is running",
        "available_books": available_books
    }



@app.get("/books")
async def get_books(
    title: str = Query(None),
    author: str = Query(None),
    genre: str = Query(None)
):
    await asyncio.sleep(0.3)

    results = books

    if title:
        results = [b for b in results if title.lower() in b["title"].lower()]

    if author:
        results = [b for b in results if author.lower() in b["author"].lower()]

    if genre:
        results = [b for b in results if genre.lower() in b["genre"].lower()]

    return {"count": len(results), "books": results}



@app.get("/available")
async def get_available_books():
    available = [b for b in books if b["available"]]
    return {"count": len(available), "available_books": available}



@app.post("/books")
async def add_book(book: Book):
    await asyncio.sleep(0.3)

    new_book = {
        "id": len(books) + 1,
        "title": book.title,
        "author": book.author,
        "genre": book.genre,
        "available": True
    }

    books.append(new_book)

    return {"message": "Book added successfully", "book": new_book}



@app.post("/borrow")
async def borrow_book(book_id: int = None, title: str = None):
    await asyncio.sleep(0.5)

    if book_id is None and title is None:
        return {"error": "Provide either book_id or title"}

    for book in books:
        if (book_id is not None and book["id"] == book_id) or \
           (title and title.lower() == book["title"].lower()):

            if book["available"]:
                book["available"] = False
                return {"message": "Book borrowed successfully"}

            return {"message": "Book is not available"}

    return {"message": "Book not found"}


@app.post("/return")
async def return_book(book_id: int = None, title: str = None):
    await asyncio.sleep(0.5)

    if book_id is None and title is None:
        return {"error": "Provide either book_id or title"}

    for book in books:
        if (book_id is not None and book["id"] == book_id) or \
           (title and title.lower() == book["title"].lower()):

            book["available"] = True
            return {"message": "Book returned successfully"}

    return {"message": "Book not found"}


@app.get("/overdue")
async def overdue_books():
    return {"overdue": []}