import os
import sys
import pandas as pd
from sqlalchemy import create_engine
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from dotenv import load_dotenv
from sqlalchemy import text

# Add backend dir (3 levels up) to path so we can import app modules
backend_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, backend_dir)

from app.models.models import ProductSimilarity

def truncate_similarities(engine):
    print("Truncating product_similarities table...")
    with engine.begin() as conn:
        conn.execute(text("TRUNCATE TABLE product_similarities"))

def get_content_matrices(engine):
    print("Fetching products for model building...")
    query = """
        SELECT p.asin, p.title, c.category_name 
        FROM amazon_products p
        LEFT JOIN amazon_categories c ON p.category_id = c.id
    """
    df = pd.read_sql(query, con=engine)
    if df.empty:
        return None, None, None, None

    df['title'] = df['title'].fillna('')
    df['category_name'] = df['category_name'].fillna('')
    df['combined_features'] = df['title'] + " " + df['category_name']
    
    tfidf = TfidfVectorizer(stop_words='english', max_features=10000)
    tfidf_matrix = tfidf.fit_transform(df['combined_features'])
    
    # Create an index mapping asin to matrix index
    product_index = pd.Series(df.index, index=df['asin']).to_dict()
    
    return df, tfidf_matrix, product_index, tfidf

def compute_content_similarities():
    # Keep existing logic for DB updates
    pass

if __name__ == "__main__":
    compute_content_similarities()
