import streamlit as st
import requests
import os
import time
from dotenv import load_dotenv

load_dotenv()
TMDB_API_KEY = os.getenv("TMDB_API_KEY")

BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:8000")
TMDB_SEARCH_URL = "https://api.themoviedb.org/3/search/movie"
TMDB_IMG_BASE = "https://image.tmdb.org/t/p/w500"

st.set_page_config(page_title="🎬 Movie Recommender", layout="wide")
st.title("🎬 Movie Recommendation System")
st.markdown("Content-based recommendations using **TF-IDF + TMDB posters**")

session = requests.Session()
session.headers.update({"User-Agent": "Mozilla/5.0"})

def safe_get(url):
    try:
        return session.get(url, timeout=10)
    except requests.exceptions.RequestException as e:
        st.error("❌ Backend API not reachable")
        st.caption(str(e))
        st.stop()

def safe_post(url, payload):
    try:
        return session.post(url, json=payload, timeout=10)
    except requests.exceptions.RequestException as e:
        st.error("❌ Backend API not reachable")
        st.caption(str(e))
        st.stop()

@st.cache_data
def load_movies():
    res = safe_get(f"{BASE_URL}/movies")
    return res.json()["movies"]

@st.cache_data(ttl=3600) 
def fetch_tmdb_details(title):
    if not TMDB_API_KEY:
        return None

    params = {
        "api_key": TMDB_API_KEY,
        "query": title,
        "include_adult": False
    }

    try:
        res = session.get(TMDB_SEARCH_URL, params=params, timeout=5)
        res.raise_for_status()
        data = res.json()

        if not data.get("results"):
            return None

        for movie in data["results"]:
            if movie["title"].lower() == title.lower():
                return {
                    "poster": TMDB_IMG_BASE + movie["poster_path"]
                    if movie.get("poster_path") else None,
                    "rating": movie.get("vote_average"),
                }

        movie = data["results"][0]
        return {
            "poster": TMDB_IMG_BASE + movie["poster_path"]
            if movie.get("poster_path") else None,
            "rating": movie.get("vote_average"),
        }

    except requests.exceptions.RequestException:
        return None

movies = load_movies()

movie_name = st.selectbox(
    "Select a movie",
    movies,
    index=None,
    placeholder="Start typing to search..."
)

if st.button("Recommend 🚀"):
    if movie_name is None:
        st.warning("Please select a movie")
    else:
        with st.spinner("Finding similar movies..."):
            res = safe_post(
                f"{BASE_URL}/similar",
                {
                    "movie_name": movie_name,
                    "top_n": 5
                }
            )

        recommendations = res.json()["recommendations"]
        st.subheader(f"🎥 Movies similar to **{movie_name}**")

        cols = st.columns(5)

        for idx, rec in enumerate(recommendations):
            tmdb = fetch_tmdb_details(rec["title"])

            with cols[idx]:
                if tmdb and tmdb["poster"]:
                    st.image(tmdb["poster"], use_container_width=True)
                else:
                    st.write("No poster available")

                st.markdown(f"**{rec['title']}**")
                st.progress(rec["confidence"] / 100)
                st.caption(f"Similarity: {rec['confidence']}%")

                if tmdb and tmdb["rating"]:
                    st.caption(f"⭐ TMDB Rating: {tmdb['rating']}")

            time.sleep(0.1)