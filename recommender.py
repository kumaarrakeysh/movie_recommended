import pandas as pd
import nltk
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('stopwords')
from nltk.corpus import stopwords

STOPWORDS = set(stopwords.words("english"))

def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    words = text.split()
    words = [word for word in words if word not in STOPWORDS]
    return " ".join(words)


class MovieRecommender:

    def __init__(self, csv_path):
        self.df = pd.read_csv(csv_path)
        self.df.dropna(inplace=True)

        self.df["clean_story"] = self.df["Storyline"].apply(clean_text)

        self.vectorizer = TfidfVectorizer(max_features=5000)
        self.tfidf_matrix = self.vectorizer.fit_transform(self.df["clean_story"])

    def recommend(self, user_input, top_n=5):
        cleaned_input = clean_text(user_input)
        input_vector = self.vectorizer.transform([cleaned_input])

        similarity_scores = cosine_similarity(input_vector, self.tfidf_matrix)
        scores = similarity_scores[0]

        top_indices = scores.argsort()[-top_n:][::-1]

        recommendations = self.df.iloc[top_indices][["Movie Name", "Storyline"]]
        return recommendations