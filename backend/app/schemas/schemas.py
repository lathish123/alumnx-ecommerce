from pydantic import BaseModel, ConfigDict
from typing import Optional, List
from datetime import datetime

class CategoryBase(BaseModel):
    id: int
    category_name: Optional[str] = None
    model_config = ConfigDict(from_attributes=True)

class ProductBase(BaseModel):
    asin: str
    title: Optional[str] = None
    imgUrl: Optional[str] = None
    productURL: Optional[str] = None
    stars: Optional[float] = None
    reviews: Optional[int] = None
    price: Optional[float] = None
    listPrice: Optional[float] = None
    category_id: Optional[int] = None
    isBestSeller: Optional[bool] = None
    boughtInLastMonth: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class PaginatedProducts(BaseModel):
    items: List[ProductBase]
    total: int
    page: int
    size: int
    pages: int

class UserBase(BaseModel):
    user_id: int
    name: Optional[str] = None
    email: Optional[str] = None
    age_group: Optional[str] = None
    gender: Optional[str] = None
    country: Optional[str] = None
    created_at: Optional[datetime] = None
    model_config = ConfigDict(from_attributes=True)

class RecommendationBase(BaseModel):
    id: int
    user_id: int
    product_id: str
    score: float
    product: Optional[ProductBase] = None
    model_config = ConfigDict(from_attributes=True)

class SimilarProductBase(BaseModel):
    id: int
    product_id: str
    similar_product_id: str
    similarity_score: float
    similar_product: Optional[ProductBase] = None
    model_config = ConfigDict(from_attributes=True)
