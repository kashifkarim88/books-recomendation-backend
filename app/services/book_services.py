import pickle
import numpy as np
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Paths
DATA_PATH = BASE_DIR / "data" / "popular.pkl"
MODEL_PATH = BASE_DIR / "model"

# Load popular books
with open(DATA_PATH, "rb") as f:
    popular_df = pickle.load(f)

# Load recommendation models
with open(MODEL_PATH / "pt.pkl", "rb") as f:
    pt = pickle.load(f)

with open(MODEL_PATH / "books.pkl", "rb") as f:
    books_df = pickle.load(f)

with open(MODEL_PATH / "similarity_scores.pkl", "rb") as f:
    similarity_scores = pickle.load(f)



def get_popular_books():
    return popular_df.to_dict(orient="records")


def recommend_books(book_name: str):
    if book_name not in pt.index:
        return {"error": "Book not found"}

    index = np.where(pt.index == book_name)[0][0]

    similar_items = sorted(
        list(enumerate(similarity_scores[index])),
        key=lambda x: x[1],
        reverse=True
    )[1:6]

    recommendations = []

    for i in similar_items:
        temp_df = books_df[books_df['Book-Title'] == pt.index[i[0]]]

        item = {
            "title": temp_df.drop_duplicates("Book-Title")["Book-Title"].values[0],
            "author": temp_df.drop_duplicates("Book-Title")["Book-Author"].values[0],
            "image": temp_df.drop_duplicates("Book-Title")["Image-URL-M"].values[0]
        }

        recommendations.append(item)

    return recommendations
