from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List
from app.database import get_db
from app.models import models
from app.schemas import schemas

router = APIRouter(
    prefix="/api/users",
    tags=["Users"]
)

@router.get("/{user_id}/recommendations", response_model=List[schemas.RecommendationBase])
def get_user_recommendations(user_id: int, limit: int = Query(10, ge=1, le=50), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.user_id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    recs = db.query(models.Recommendation)\
        .filter(models.Recommendation.user_id == user_id)\
        .order_by(desc(models.Recommendation.score))\
        .limit(limit)\
        .all()
    
    results = []
    
    if recs:
        for rec in recs:
            prod = db.query(models.AmazonProduct).filter(models.AmazonProduct.asin == rec.product_id).first()
            if prod:
                rec_dict = rec.__dict__
                rec_dict["product"] = prod
                results.append(rec_dict)
    else:
        # Fallback to trending products (Cold Start Strategy)
        trending = db.query(models.AmazonProduct)\
            .order_by(desc(models.AmazonProduct.boughtInLastMonth))\
            .limit(limit)\
            .all()
        
        for i, prod in enumerate(trending):
            results.append({
                "id": -1 - i, # Mock ID
                "user_id": user_id,
                "product_id": prod.asin,
                "score": 0.0,
                "product": prod
            })

    return results
