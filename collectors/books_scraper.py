import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from config.settings import BASE_URL, REQUEST_TIMEOUT, HEADERS


def create_session():
    session = requests.Session()

    retry_strategy = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"]
    )

    adapter = HTTPAdapter(max_retries=retry_strategy)

    session.mount("https://", adapter)
    session.mount("http://", adapter)

    return session


def scrape_books():
    session = create_session()
    next_url = BASE_URL
    all_books = []

    try:
        while next_url:
            response = session.get(
                next_url,
                headers=HEADERS,
                timeout=REQUEST_TIMEOUT
            )

            response.raise_for_status()
            response.encoding = "utf-8"

            soup = BeautifulSoup(response.text, "html.parser")

            for book in soup.select("article.product_pod"):
                name = book.h3.a["title"]
                product_url = urljoin(next_url, book.h3.a["href"])

                price_text = book.select_one(".price_color").text
                price = float(price_text.replace("\u00a3", "").strip())

                availability = book.select_one(
                    ".availability"
                ).text.strip()

                rating = book.select_one(
                    ".star-rating"
                )["class"][1]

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

    finally:
        session.close()
