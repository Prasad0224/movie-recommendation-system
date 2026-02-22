# 🎬 Movie Recommendation System

A content-based movie recommendation app that suggests **5 similar movies** based on TF-IDF similarity.  
Built with **FastAPI** (backend) and **Streamlit** (frontend), fully **Dockerized**.

---

## ✅ Working
- Select a movie from the dropdown
- Get **5 similar movie recommendations**
- Shows similarity confidence
- Fetches posters & ratings using TMDB API

---

## ▶️ How to Run (Docker)

### 1. Create `.env`
```env
TMDB_API_KEY=your_tmdb_api_key_here
```
### 2. Run the app
```bash
docker run -p 8000:8000 -p 8501:8501 --env-file .env wizard2402/movie-recommendation-system
```
### 3.Access
Streamlit UI: http://localhost:8501
FastAPI Docs: http://localhost:8000/docs