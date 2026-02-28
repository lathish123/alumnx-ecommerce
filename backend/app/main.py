from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.routers import products, users

# This creates all tables at startup if they don't exist
# In a real production system you'd use Alembic, but this is sufficient here
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="E Commerce Engine API",
    description="Product Recommendation Platform APIs",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, change to the frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(products.router)
app.include_router(users.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the E Commerce Engine Recommendation API"}
