import streamlit as st
import pandas as pd
import numpy as np

# -----------------------------
# APP TITLE
# -----------------------------
st.set_page_config(page_title="CineMatch", layout="centered")
st.title("🎬 CineMatch – Movie Recommendation System")
st.write("Enter a User ID to get personalized movie recommendations")

# -----------------------------
# DUMMY DATA (DEMO PURPOSE)
# -----------------------------

# 5 users × 10 movies (ratings matrix)
user_movie_filled = pd.DataFrame(
    [
        [5, 4, 0, 0, 3, 0, 0, 2, 0, 0],
        [0, 0, 4, 5, 0, 3, 0, 0, 2, 0],
        [2, 0, 0, 0, 5, 4, 3, 0, 0, 0],
        [0, 3, 5, 0, 0, 0, 4, 2, 0, 0],
        [4, 0, 0, 3, 0, 0, 0, 5, 2, 1],
    ]
)

# Movie IDs
movie_ids = user_movie_filled.columns

# Movie titles
movie_titles = {
    0: "Inception",
    1: "Interstellar",
    2: "The Dark Knight",
    3: "Avengers: Endgame",
    4: "Titanic",
    5: "Forrest Gump",
    6: "Gladiator",
    7: "Joker",
    8: "Avatar",
    9: "Parasite",
}

# -----------------------------
# SIMPLE RECOMMENDATION LOGIC
# (Average rating based)
# -----------------------------
reco_matrix = user_movie_filled.values.astype(float)

# Fill zeros with column mean (simple ML logic)
movie_means = np.where(
    user_movie_filled.mean().values == 0,
    3,
    user_movie_filled.mean().values
)

for i in range(reco_matrix.shape[0]):
    for j in range(reco_matrix.shape[1]):
        if reco_matrix[i][j] == 0:
            reco_matrix[i][j] = movie_means[j]

# -----------------------------
# USER INPUT
# -----------------------------
user_id = st.number_input(
    "User ID (1 to 5)",
    min_value=1,
    max_value=5,
    step=1
)

# -----------------------------
# BUTTON LOGIC (YOUR CODE)
# -----------------------------
if st.button("🎯 Recommend Movies"):
    try:
        user_index = int(user_id) - 1

        # Predicted scores for the user
        scores = reco_matrix[user_index]
        recommendations = pd.Series(scores, index=movie_ids)

        # Movies already watched
        user_rated = user_movie_filled.iloc[user_index]
        watched_movies = user_rated[user_rated > 0].index

        # Remove watched movies
        recommendations = recommendations.drop(watched_movies)

        # Top 5 recommendations
        top_movies = recommendations.sort_values(ascending=False).head(5)

        st.subheader("⭐ Top Recommended Movies (Not Watched Yet)")

        for movie_id in top_movies.index:
            st.write("🎥", movie_titles.get(movie_id, "Unknown Movie"))

    except Exception as e:
        st.error("Something went wrong 😢")
