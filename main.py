from fastapi import FastAPI
import pickle
import pandas as pd

# --------------------
# Load model files
# --------------------
reco_matrix = pickle.load(open("reco_matrix.pkl", "rb"))
movie_titles = pickle.load(open("movies.pkl", "rb"))
movie_ids = pickle.load(open("movie_ids.pkl", "rb"))
user_movie = pickle.load(open("user_movie.pkl", "rb"))

app = FastAPI(title="CineMatch Recommendation API")


# --------------------
# Health Check Route
# --------------------
@app.get("/health")
def health():
    return {"status": "CineMatch API is running"}


# --------------------
# Recommendation Route
# --------------------
@app.post("/predict")
def recommend_movies(user_id: int, top_k: int = 5):
    try:
        user_index = user_id - 1

        scores = reco_matrix[user_index]
        recommendations = pd.Series(scores, index=movie_ids)

        watched = user_movie.iloc[user_index]
        watched_movies = watched[watched > 0].index

        recommendations = recommendations.drop(watched_movies)

        top_movies = recommendations.sort_values(ascending=False).head(top_k)

        result = []
        for movie_id in top_movies.index:
            result.append(movie_titles.get(movie_id, "Unknown Movie"))

        return {
            "user_id": user_id,
            "recommended_movies": result
        }

    except:
        return {"error": "Invalid user ID"}
