from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
import sqlite3

app = FastAPI()


def dict_factory(cursor, row):
    d = {}
    for idx, col in enumerate(cursor.description):
        d[col[0]] = row[idx]
    return d

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <h1>Distant Reading Archive</h1>
    <p>This site is a prototype API for distant reading of science fiction novels.</p>
    """

@app.get("/api/v1/resources/books/all")
def get_all():
    connection = sqlite3.connect('data/books.db')
    connection.row_factory = dict_factory
    cursor = connection.cursor()
    select_books = "SELECT * FROM books"
    result = cursor.execute(select_books).fetchall()
    connection.close()
    return {'books': result}

@app.get("/api/v1/resources/books/filter")
def filter_table(id: int | None = None, published: int | None = None, author: str | None = None):
    if not (id or published or author):
        raise HTTPException(status_code=404, detail="page not found")
    query = "SELECT * FROM books WHERE"
    to_filter = []
    if id:
        query += ' id=? AND'
        to_filter.append(id)
    if published:
        query += ' published=? AND'
        to_filter.append(published)
    if author:
        query += ' author=? AND'
        to_filter.append(author)
    query = query[:-4] + ";"
    connection = sqlite3.connect('data/books.db')
    connection.row_factory = dict_factory
    cursor = connection.cursor()
    result = cursor.execute(query, to_filter).fetchall()
    connection.close()
    return {'books': result}

@app.get("/api/v1/resources/books/{author}")
def get_by_author(author: str):
    connection = sqlite3.connect('data/books.db')
    connection.row_factory = dict_factory
    cursor = connection.cursor()
    select_books = "SELECT * FROM books WHERE author=?"
    result = cursor.execute(select_books, (author,)).fetchall()
    connection.close()
    return {'books': result}