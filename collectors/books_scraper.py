import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


BASE_URL = "https://books.toscrape.com/"


def scrape_books():
    next_url = BASE_URL
    all_books = []

    while next_url:
        response = requests.get(next_url, timeout=15)
        response.raise_for_status()
        response.encoding = "utf-8"

        soup = BeautifulSoup(response.text, "html.parser")

        for book in soup.select("article.product_pod"):
            name = book.h3.a["title"]
            product_url = urljoin(next_url, book.h3.a["href"])

            price_text = book.select_one(".price_color").text
            price = float(price_text.replace("\u00a3", "").strip())

            availability = book.select_one(".availability").text.strip()
            rating = book.select_one(".star-rating")["class"][1]

            all_books.append({
                "name": name,
                "price": price,
                "rating": rating,
                "availability": availability,
                "product_url": product_url
            })

        next_button = soup.select_one("li.next a")
        next_url = (
            urljoin(next_url, next_button["href"])
            if next_button else None
        )

    return all_books
