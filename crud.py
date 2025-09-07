# app/crud.py
from pymongo import MongoClient
from bson import ObjectId
from app.models import Book
from typing import List, Optional

# MongoDB setup
client = MongoClient("mongodb://mongodb:27017/")
db = client["bookdb"]
collection = db["books"]

# Create a book
def create_book(book: Book):
    book_dict = book.dict()
    result = collection.insert_one(book_dict)
    return str(result.inserted_id)

# Get a single book by ID
def get_book(book_id: str):
    book = collection.find_one({"_id": ObjectId(book_id)})
    if book:
        book["_id"] = str(book["_id"])
        return book
    return None

# Get all books
def get_books():
    books = collection.find()
    return [
        {"_id": str(book["_id"]), "title": book["title"], "author": book["author"], "published_year": book["published_year"]}
        for book in books
    ]

# Update a book by ID
def update_book(book_id: str, book: Book):
    updated_data = {k: v for k, v in book.dict(exclude_unset=True).items()}
    result = collection.update_one({"_id": ObjectId(book_id)}, {"$set": updated_data})
    return result.modified_count > 0

# Delete a book by ID
def delete_book(book_id: str):
    result = collection.delete_one({"_id": ObjectId(book_id)})
    return result.deleted_count > 0
