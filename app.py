import streamlit as st
from recommender import MovieRecommender

st.set_page_config(page_title="IMDb Movie Recommender", layout="wide")

st.title("IMDb Movie Recommendation System")
st.write("Enter a movie storyline and get top 5 similar movies.")

@st.cache_resource
def load_model():
    return MovieRecommender("data/movies_2024.csv")

model = load_model()

user_input = st.text_area("Enter Movie Storyline Here:")

if st.button("Recommend Movies"):
    if user_input.strip() == "":
        st.warning("Please enter a storyline.")
    else:
        results = model.recommend(user_input)

        st.subheader("Top 5 Recommended Movies")

        for index, row in results.iterrows():
            st.markdown(f"###  {row['Movie Name']}")
            st.write(row["Storyline"])
            st.markdown("---")