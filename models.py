# app/models.py
from pydantic import BaseModel
from typing import Optional

class Book(BaseModel):
    title: str
    author: str
    published_year: int

class BookUpdate(BaseModel):
    title: Optional[str]
    author: Optional[str]
    published_year: Optional[int]
