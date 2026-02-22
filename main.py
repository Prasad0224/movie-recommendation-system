from fastapi import FastAPI, HTTPException
from schema.user_input import SimilarMovies
from model.predict import recommend_similar, new_df

app = FastAPI(
    title="Movie Recommendation API",
    description="Content-Based Movie Recommender (TF-IDF)"
)

@app.get("/")
def home():
    return {
        "status": "Movie content-based recommender running",
        "total_movies": len(new_df)
    }

@app.get("/movies")
def get_movies():
    return {
        "movies": sorted(new_df["title"].unique().tolist())
    }

@app.post("/similar")
def similar_movies(req: SimilarMovies):
    recommendations = recommend_similar(req.movie_name, req.top_n)

    if not recommendations:
        raise HTTPException(status_code=404, detail="Movie not found")

    return {
        "type": "content_based",
        "input_movie": req.movie_name,
        "recommendations": recommendations
    }