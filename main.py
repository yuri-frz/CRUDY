# app/main.py
from fastapi import FastAPI, HTTPException
from app.crud import create_book, get_book, get_books, update_book, delete_book
from app.models import Book, BookUpdate
from fastapi.responses import JSONResponse

app = FastAPI()

# Create a new book
@app.post("/books/")
async def create_new_book(book: Book):
    book_id = create_book(book)
    return JSONResponse(content={"id": book_id}, status_code=201)

# Get a single book by ID
@app.get("/books/{book_id}")
async def read_book(book_id: str):
    book = get_book(book_id)
    if book:
        return book
    raise HTTPException(status_code=404, detail="Book not found")

# Get all books
@app.get("/books/")
async def read_books():
    books = get_books()
    return {"books": books}

# Update a book by ID
@app.put("/books/{book_id}")
async def update_book_info(book_id: str, book: BookUpdate):
    if update_book(book_id, book):
        return {"msg": "Book updated successfully"}
    raise HTTPException(status_code=404, detail="Book not found")

# Delete a book by ID
@app.delete("/books/{book_id}")
async def delete_book_info(book_id: str):
    if delete_book(book_id):
        return {"msg": "Book deleted successfully"}
    raise HTTPException(status_code=404, detail="Book not found")
