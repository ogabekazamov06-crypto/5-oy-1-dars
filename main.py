

from fastapi import  FastAPI
import uvicorn
books = [
    {'id': 1, 'name': "Hamsa", 'author': 'Alisher Navoiy', 'price': 600000},
    {'id': 2, 'name': 'Boburnoma', 'author': 'Zahiriddin Muhammad Bobur', 'price': 350000},
    {'id': 3, 'name': 'Ufq', 'author': 'Said Ahmad', 'price': 80000},
    {'id': 4, 'name': 'Kichkina Shahzoda', 'author': 'Antuan De Send', 'price': 50000}
]


app = FastAPI()
@app.get("/")
def hello():
    return  {"message": "hello world"}
@app.get('/books/')
def get_books():
    return  books


if __name__ == '__main__':
    uvicorn.run(app="main:app",port=8001,reload=True)