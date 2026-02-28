from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import desc, or_, and_
from typing import List, Optional
from app.database import get_db
from app.models import models
from app.schemas import schemas

router = APIRouter(
    prefix="/api/products",
    tags=["Products"]
)

@router.get("", response_model=schemas.PaginatedProducts)
def get_products(
    page: int = Query(1, ge=1, description="Page number"),
    size: int = Query(20, ge=1, le=100, description="Page size"),
    category_id: Optional[int] = Query(None, description="Filter by Category ID"),
    search: Optional[str] = Query(None, description="Search by Title"),
    sort_by: Optional[str] = Query(None, description="Sort field (price, stars)"),
    sort_order: Optional[str] = Query("desc", description="asc or desc"),
    db: Session = Depends(get_db)
):
    query = db.query(models.AmazonProduct)

    if category_id:
        query = query.filter(models.AmazonProduct.category_id == category_id)
    
    if search:
        query = query.filter(models.AmazonProduct.title.ilike(f"%{search}%"))

    if sort_by == "price":
        if sort_order == "desc":
            query = query.order_by(desc(models.AmazonProduct.price))
        else:
            query = query.order_by(models.AmazonProduct.price)
    elif sort_by == "stars":
        if sort_order == "desc":
           query = query.order_by(desc(models.AmazonProduct.stars))
        else:
           query = query.order_by(models.AmazonProduct.stars)
    else:
        # Default to Alphabetical order
        query = query.order_by(models.AmazonProduct.title.asc())

    total = query.count()
    total_pages = (total + size - 1) // size
    
    offset = (page - 1) * size
    products = query.offset(offset).limit(size).all()

    return {
        "items": products,
        "total": total,
        "page": page,
        "size": size,
        "pages": total_pages
    }

@router.get("/trending", response_model=List[schemas.ProductBase])
def get_trending_products(
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    products = db.query(models.AmazonProduct)\
        .order_by(desc(models.AmazonProduct.boughtInLastMonth))\
        .limit(limit)\
        .all()
    return products

@router.get("/top-rated", response_model=List[schemas.ProductBase])
def get_top_rated_products(
    min_reviews: int = Query(100, description="Minimum reviews required"),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    products = db.query(models.AmazonProduct)\
        .filter(models.AmazonProduct.reviews >= min_reviews)\
        .order_by(desc(models.AmazonProduct.stars))\
        .limit(limit)\
        .all()
    return products

@router.get("/{asin}", response_model=schemas.ProductBase)
def get_product_details(asin: str, db: Session = Depends(get_db)):
    product = db.query(models.AmazonProduct).filter(models.AmazonProduct.asin == asin).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.get("/{asin}/similar", response_model=List[schemas.SimilarProductBase])
def get_similar_products(asin: str, limit: int = Query(5, ge=1, le=20), db: Session = Depends(get_db)):
    similar = db.query(models.ProductSimilarity)\
        .filter(models.ProductSimilarity.product_id == asin)\
        .order_by(desc(models.ProductSimilarity.similarity_score))\
        .limit(limit)\
        .all()
    
    # Eagerly load or just fetch the underlying product info here if necessary
    # In Pydantic schema we set from_attributes=True so standard joins/relationships work
    # We will fetch manually to keep the query simple as we didn't define a relationship strictly in model
    
    results = []
    for sim in similar:
        prod = db.query(models.AmazonProduct).filter(models.AmazonProduct.asin == sim.similar_product_id).first()
        if prod:
            sim_dict = sim.__dict__
            sim_dict["similar_product"] = prod
            results.append(sim_dict)
    
    return results
