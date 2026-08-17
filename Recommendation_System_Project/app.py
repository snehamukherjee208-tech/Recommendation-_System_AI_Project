import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

@st.cache_data
def load_data():
    df = pd.read_csv("movies.csv")
    required = ["title", "genre", "overview", "keywords", "cast", "director"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns in movies.csv: {missing}")

    for col in required:
        df[col] = df[col].fillna("").astype(str)

    # Combine the movie information used by the content-based model.
    df["combined_features"] = (
        df["genre"] + " " +
        df["overview"] + " " +
        df["keywords"] + " " +
        df["cast"] + " " +
        df["director"]
    )
    return df

@st.cache_resource
def build_model(texts):
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(texts)
    similarity = cosine_similarity(matrix)
    return vectorizer, similarity

try:
    movies = load_data()
    _, similarity = build_model(movies["combined_features"].tolist())
except Exception as e:
    st.error(f"Could not load the project data: {e}")
    st.stop()

def recommend(movie_title, n=5):
    index = movies.index[movies["title"] == movie_title][0]
    scores = list(enumerate(similarity[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    recommendations = []
    for idx, score in scores[1:]:
        recommendations.append({
            "title": movies.iloc[idx]["title"],
            "genre": movies.iloc[idx]["genre"],
            "director": movies.iloc[idx]["director"],
            "score": float(score),
            "overview": movies.iloc[idx]["overview"]
        })
        if len(recommendations) == n:
            break
    return recommendations

st.title("🎬 Movie Recommendation System")
st.write(
    "A simple **content-based recommendation system** that recommends movies "
    "similar to your selected movie using TF-IDF and cosine similarity."
)

st.sidebar.header("⚙️ Recommendation Settings")
n = st.sidebar.slider("Number of recommendations", 3, 10, 5)

selected_movie = st.selectbox(
    "Choose a movie you like:",
    movies["title"].tolist()
)

if st.button("✨ Recommend Movies", type="primary"):
    selected_row = movies[movies["title"] == selected_movie].iloc[0]

    st.subheader(f"Selected Movie: {selected_movie}")
    col1, col2 = st.columns([1, 2])
    with col1:
        st.metric("Genre", selected_row["genre"])
        st.metric("Director", selected_row["director"])
    with col2:
        st.write("**Overview**")
        st.write(selected_row["overview"])

    st.divider()
    st.subheader("🍿 Recommended Movies")

    results = recommend(selected_movie, n)

    for i, item in enumerate(results, start=1):
        with st.container(border=True):
            st.markdown(f"### {i}. {item['title']}")
            c1, c2 = st.columns([1, 3])
            with c1:
                st.write(f"**Genre:** {item['genre']}")
                st.write(f"**Director:** {item['director']}")
                st.write(f"**Similarity:** {item['score']:.2%}")
            with c2:
                st.write(item["overview"])

st.divider()
st.caption("Project: Recommendation System | Technique: Content-Based Filtering | TF-IDF + Cosine Similarity")
