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
        "status": "Movie recommender API running",
        "total_movies": len(new_df)
    }

@app.get("/health")
def health_check():
    if new_df is None:
        raise HTTPException(
            status_code=503,
            detail="Model not loaded"
        )

    return {
        "status": "OK",
        "model_loaded": True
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