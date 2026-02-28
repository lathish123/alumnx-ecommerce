"""
Run this ONCE manually to build and save ML models to disk.
This script extracts matrices from the database and saves them as pickle files
for fast loading in the live API.
"""

import pickle
import os
import sys

# Add current directory to path so we can import app modules
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

from app.database import engine
from app.ml.collaborative import get_collaborative_matrices
from app.ml.content_based import get_content_matrices

MODELS_DIR = os.path.join(current_dir, "models")
os.makedirs(MODELS_DIR, exist_ok=True)

print("🚀 Building and saving models — this runs once ...")

# ── Save Collaborative Model ──────────────────────────────────────────────────
print("\n[1/2] Building collaborative model ...")
matrix, sim_matrix = get_collaborative_matrices(engine)

if matrix is not None:
    with open(os.path.join(MODELS_DIR, "cf_matrix.pkl"), "wb") as f:
        pickle.dump(matrix, f)
    with open(os.path.join(MODELS_DIR, "cf_sim_matrix.pkl"), "wb") as f:
        pickle.dump(sim_matrix, f)
    print("✓ Collaborative model saved")
else:
    print("! Skipping Collaborative: No rating data found in DB")

# ── Save Content Model ────────────────────────────────────────────────────────
print("\n[2/2] Building content model ...")
product_df, tfidf_matrix, product_index, vectorizer = get_content_matrices(engine)

if product_df is not None:
    with open(os.path.join(MODELS_DIR, "product_df.pkl"), "wb") as f:
        pickle.dump(product_df, f)
    with open(os.path.join(MODELS_DIR, "tfidf_matrix.pkl"), "wb") as f:
        pickle.dump(tfidf_matrix, f)
    with open(os.path.join(MODELS_DIR, "product_index.pkl"), "wb") as f:
        pickle.dump(product_index, f)
    with open(os.path.join(MODELS_DIR, "vectorizer.pkl"), "wb") as f:
        pickle.dump(vectorizer, f)
    print("✓ Content model saved")
else:
    print("! Skipping Content: No product data found in DB")

engine.dispose()
print(f"\n✅ All models saved to {MODELS_DIR} — run uvicorn now")
