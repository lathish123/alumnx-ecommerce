from sqlalchemy import Column, String, Float, Boolean, DateTime, BigInteger, Text
from datetime import datetime
from app.database import Base

class AmazonCategory(Base):
    __tablename__ = "amazon_categories"

    id = Column(BigInteger, primary_key=True, index=True)
    category_name = Column(Text)
    
class AmazonProduct(Base):
    __tablename__ = "amazon_products"

    asin = Column(String(50), primary_key=True, index=True)
    title = Column(Text)
    imgUrl = Column(Text)
    productURL = Column(Text)
    stars = Column(Float, index=True)
    reviews = Column(BigInteger, index=True)
    price = Column(Float)
    listPrice = Column(Float)
    category_id = Column(BigInteger, index=True)
    isBestSeller = Column(Boolean)
    boughtInLastMonth = Column(BigInteger, index=True)
    
class User(Base):
    __tablename__ = "users"

    user_id = Column(BigInteger, primary_key=True, index=True)
    name = Column(Text)
    email = Column(Text)
    age_group = Column(Text)
    gender = Column(Text)
    country = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

class ProductRating(Base):
    __tablename__ = "product_ratings"

    rating_id = Column(BigInteger, primary_key=True, index=True)
    user_id = Column(BigInteger, index=True)
    product_id = Column(String(50), index=True)
    rating = Column(BigInteger)
    review = Column(Text)
    rated_at = Column(DateTime, default=datetime.utcnow)

class ProductSimilarity(Base):
    __tablename__ = "product_similarities"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    product_id = Column(String(50), index=True)
    similar_product_id = Column(String(50))
    similarity_score = Column(Float)

class Recommendation(Base):
    __tablename__ = "recommendations"

    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    user_id = Column(BigInteger, index=True)
    product_id = Column(String(50))
    score = Column(Float)
