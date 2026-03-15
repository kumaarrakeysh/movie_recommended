# IMDb Movie Recommendation System Using Storylines

## 📌 Project Overview
This project scrapes IMDb 2024 movies and recommends similar movies using NLP techniques. The user can enter a movie storyline, and the system recommends the top 5 similar movies based on cosine similarity of their TF-IDF vectors.

## 📂 Code Structure
- **`scrapper.py`**: Uses Selenium to scrape movie titles and storylines from IMDb for the year 2024. Saves the data to `data/movies_2024.csv`.
- **`recommender.py`**: Defines the `MovieRecommender` class. It loads the scraped CSV data, cleans the text (removes punctuation, lowercase, stopwords), applies TF-IDF vectorization, and computes recommendations using Cosine Similarity.
- **`app.py`**: A front-end web application built using Streamlit. It takes user input (movie storyline) and interacts with `recommender.py` to display the top 5 recommended movies.
- **`data/`**: Directory where the scraped dataset (`movies_2024.csv`) is stored.

## 🛠 Technologies Used
- HTML/CSS (via Streamlit)
- Python
- Selenium (Web Scraping)
- Pandas (Data Manipulation)
- NLTK & Scikit-learn (NLP: TF-IDF, Cosine Similarity)
- Streamlit (Web App UI)

## 🚀 How to Run

1. **Install requirements:** Ensure you have Python installed, then install the necessary dependencies (Streamlit, Pandas, NLTK, Scikit-learn, Selenium, webdriver-manager).
   ```bash
   pip install streamlit pandas nltk scikit-learn selenium webdriver-manager
   ```

2. **Run Data Scraper:**
   ```bash
   python scrapper.py
   ```
   *This will collect the latest movie data and save it in the `data/` folder.*

3. **Run Streamlit App:**
   ```bash
   streamlit run app.py
   ```
   *The application will launch in your default web browser.*

## 📊 Algorithm
- **Text Cleaning**: Lowercases text, removes punctuation and English stopwords.
- **TF-IDF Vectorization**: Converts the cleaned storylines into an embedding matrix (max 5000 features).
- **Cosine Similarity**: Recommends movies by calculating the cosine similarity between the user input's vectorized storylines and the dataset's matrix.

## 👨‍💻 Author
Rakesh Kumar