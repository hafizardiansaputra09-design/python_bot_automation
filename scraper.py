import requests
from bs4 import BeautifulSoup
from config import TARGET_URL

def fetch_books():
    headers = {
        "User-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"
    }

    try:
        response = requests.get(TARGET_URL, headers= headers, timeout=10)
        response.raise_for_status()
        response.encoding = 'utf-8'  # Ensure correct encoding for special characters

        soup = BeautifulSoup(response.text, "html.parser")
        articles = soup.find_all("article", class_="product_pod")

        books_data = []
        for article in articles:
            title = article.h3.a["title"]
            price = article.find("p", class_="price_color").text
            rating_class = article.find("p", class_="star-rating")["class"]
            rating = rating_class[1] if len(rating_class) > 1 else "Unkown"
            books_data.append({
                "title": title,
                "price": price,
                "rating": rating
            })
        return books_data
    except requests.RequestException as e:
        print(f"Error fetching books: {e}")
        return []