import joblib
import pandas as pd

new_df = joblib.load("model/new_df.joblib")
similarity = joblib.load("model/tfidf_similarity.joblib", mmap_mode="r")

def recommend_similar(movie_name: str, top_n: int = 5):
    if movie_name not in new_df["title"].values:
        return []

    index = new_df[new_df["title"] == movie_name].index[0]
    scores = similarity[index]

    top_movies = sorted(
        enumerate(scores),
        key=lambda x: x[1],
        reverse=True
    )[1 : top_n + 1]

    results = []
    for i, score in top_movies:
        row = new_df.iloc[i]

        results.append({
            "title": row["title"],
            "confidence": round(float(score) * 100, 2),
            "tmdb_id": int(row["id"]) if not pd.isna(row["id"]) else None
        })

    return results