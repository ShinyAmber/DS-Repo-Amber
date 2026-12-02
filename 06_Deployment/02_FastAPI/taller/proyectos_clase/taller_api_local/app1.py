from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

app = FastAPI()

books = [
    {'id': 0,
     'title': 'A Fire Upon the Deep',
     'author': 'Vernor Vinge',
     'first_sentence': 'The coldsleep itself was dreamless.',
     'published': '1992'},
    {'id': 1,
     'title': 'The Ones Who Walk Away From Omelas',
     'author': 'Ursula K. Le Guin',
     'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.',
     'published': '1973'},
    {'id': 2,
     'title': 'Dhalgren',
     'author': 'Samuel R. Delany',
     'first_sentence': 'to wound the autumnal city.',
     'published': '1975'}
]

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <h1>Distant Reading Archive</h1>
    <p>This site is a prototype API for distant reading of science fiction novels.</p>
    """

@app.get("/api/v1/resources/books/all")
def api_all():
    return books

@app.get("/api/v1/resources/books")
def api_id(id: int):
    results = []
    for book in books:
        if book['id'] == id:
            results.append(book)
    return results

@app.get("/api/v1/resources/books/{title}")
def get_by_title(title: str):
    for book in books:
        if book['title'] == title:
            return book
    raise HTTPException(status_code=404, detail="Book not found")

class BookId(BaseModel):
    id: int

@app.post("/api/v2/resources/books/search")
def get_by_id(query: BookId):
    for book in books:
        if book['id'] == query.id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")

class Book(BaseModel):
    id: int
    title: str
    author: str
    first_sentence: str
    published: str

@app.post("/api/v1/resources/books", status_code=201)
def post_book(book: Book):
    books.append(book.model_dump())
    return book