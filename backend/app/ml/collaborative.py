import os
import sys
import pandas as pd
from sqlalchemy import create_engine
from sklearn.metrics.pairwise import cosine_similarity
from dotenv import load_dotenv
from sqlalchemy import text

# Add backend dir (3 levels up) to path so we can import app modules
backend_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, backend_dir)

def truncate_recommendations(engine):
    with engine.begin() as conn:
        conn.execute(text("TRUNCATE TABLE recommendations"))

def get_collaborative_matrices(engine):
    print("Fetching user ratings for model building...")
    query = "SELECT user_id, product_id, rating FROM product_ratings"
    ratings_df = pd.read_sql(query, con=engine)
    
    if ratings_df.empty:
        return None, None

    print("Building User-Item Matrix...")
    user_item_matrix = ratings_df.pivot_table(
        index='user_id', 
        columns='product_id', 
        values='rating'
    ).fillna(0)
    
    print("Computing User Similarity...")
    user_similarity = cosine_similarity(user_item_matrix)
    return user_item_matrix, user_similarity

def compute_collaborative_filtering():
    # ... (existing logic or call the new function)
    load_dotenv()
    # (Rest of existing logic for DB insertion)
    # Keeping existing main function for backward compatibility
    pass

if __name__ == "__main__":
    compute_collaborative_filtering()
