import time
import os
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

os.makedirs("data", exist_ok=True)

URL = "https://www.imdb.com/search/title/?title_type=feature&release_date=2024-01-01,2024-12-31"


def setup_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    return driver


def load_all_movies(driver, max_clicks=10):
    driver.get(URL)
    wait = WebDriverWait(driver, 10)

    clicks = 0

    while clicks < max_clicks:
        try:
            print(f"Clicking Load More... {clicks + 1}")

            load_more_button = wait.until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(., '50 more')]"))
            )

            driver.execute_script("arguments[0].click();", load_more_button)
            time.sleep(3)

            clicks += 1

        except:
            print("No more Load More button found.")
            break


def get_movie_links(driver):
    links = []
    movies = driver.find_elements(By.XPATH, "//a[contains(@href, '/title/tt')]")

    for movie in movies:
        link = movie.get_attribute("href")
        if "/title/tt" in link:
            clean_link = link.split("?")[0]
            if clean_link not in links:
                links.append(clean_link)

    print(f"Total Movies Collected: {len(links)}")
    return links


def scrape_movie(driver, url):
    driver.get(url)
    time.sleep(2)

    try:
        title = driver.find_element(By.XPATH, "//h1").text
    except:
        title = "Not Found"

    try:
        storyline = driver.find_element(By.XPATH, "//span[@data-testid='plot-xl']").text
    except:
        try:
            storyline = driver.find_element(By.XPATH, "//span[@data-testid='plot-l']").text
        except:
            storyline = "Not Available"

    return title, storyline


def main():
    driver = setup_driver()


    load_all_movies(driver, max_clicks=10)
    # 10 clicks = 50 × 100 = 500 movies

    movie_links = get_movie_links(driver)

    data = []

    for link in movie_links:
        print("Scraping:", link)
        title, storyline = scrape_movie(driver, link)
        data.append([title, storyline])

    driver.quit()

    df = pd.DataFrame(data, columns=["Movie Name", "Storyline"])
    df.to_csv("data/movies_2024.csv", index=False)

    print("Scraping Completed & Saved!")


if __name__ == "__main__":
    main()