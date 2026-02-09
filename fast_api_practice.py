from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app=FastAPI()    #python -m venv venv

class User(BaseModel):
    name:str
    email:str
    age:int
    password:str
    
class UserOut(BaseModel):
    name: str
    email: str
    age: int

@app.post("/users", response_model=UserOut)
def create_user(user: User):
    # Imagine saving user.password to DB
    return user  # FastAPI automatically filters fields

@app.get("/")
def index():
    return{"name":"First Data"}   #uvicorn fast_api_practice:app --reload

@app.get("/about")
def about():
    return{"app":"fastapi","version":"1.0"}

@app.get("/products/{id}")
def products(id:int):
    return {"id":id}

@app.get("/greet")
def greet(name:Optional[str]=None):
    return{f'Hello {name}'}

@app.get("/order")
def order(item:str, qty:int):
    return{"item":item,"qty":qty}

@app.post("/users")
def create_user(user:User):
    return {"name":user.name}

class Product(BaseModel):
    title:str
    price:float
    in_stock:bool

@app.post("/products")
def product(item:Product):
    return{"Data":item}
    # return{"message":"User Created", "user":user}

@app.get("/products")
def list_products(category: str = None, limit: int = 10):
    return {"category": category, "limit": limit}

from typing import Optional

@app.get("/items")
def get_items(search: Optional[str] = None):
    return {"search": search}
