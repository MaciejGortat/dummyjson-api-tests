from pydantic import BaseModel, HttpUrl

class ProductModel(BaseModel):
    id: int
    title: str
    price: float
    stock: int
    category: str
    thumbnail: HttpUrl