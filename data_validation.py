from fastapi import FastAPI
from pydantic import BaseModel,Field
from typing import Optional,List
app=FastAPI()
class Product(BaseModel):
    name:str= Field(..., min_length=3,max_length=50, description="Product name (3-50 chars)")
    price:float=Field(...,gt=0, description="product price must be greater than 0")
    quantity: int = Field(..., ge=1, le=100, description="Quantity must be between 1-100")
    tags:Optional[List[str]]=Field(None)
    category:Optional[str]=Field(None,max_length=30)
    sku:Optional[str]=Field(None,pattern="^[A-Z0-9]{6}$",description="SKU must be 6 characters, Uppercase letters/numbers")


class ProductResponse(BaseModel):
    name:str= Field(..., min_length=3,max_length=50, description="Product name (3-50 chars)")
    price:float=Field(...,gt=0, description="product price must be greater than 0")

@app.post("/products/",response_model=ProductResponse)
def create_product(product:Product):
    # return{"message":"Product Created successfully",
    #        "product":product}
    return product

@app.post("/products/",response_model=ProductResponse)   #write product out

@app.get("/home")
def home():
    return {"message":"FastAPI Validation example"}