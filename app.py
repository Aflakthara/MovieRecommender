import streamlit as st
import pickle
import pandas as pd

# load data
movies = pickle.load(open("movies.pkl","rb"))
similarity = pickle.load(open("similarity.pkl","rb"))

st.set_page_config(page_title="Movie Recommender", layout="centered")

st.title("🎬 Movie Recommendation System")
st.write("Get movie recommendations instantly")

# movie list for dropdown
movie_list = movies["title"].values
selected_movie = st.selectbox("Choose a movie", movie_list)

# recommendation function
def recommend(movie):
    movie_index = movies[movies["title"] == movie].index[0]
    distances = similarity[movie_index]
    
    movie_list = sorted(list(enumerate(distances)),
                        reverse=True,
                        key=lambda x: x[1])[1:6]
    
    recommended = []
    for i in movie_list:
        recommended.append(movies.iloc[i[0]].title)
    return recommended

# button
if st.button("Recommend"):
    recommendations = recommend(selected_movie)
    
    st.subheader("Top Recommendations:")
    for movie in recommendations:
        st.write("👉", movie)
