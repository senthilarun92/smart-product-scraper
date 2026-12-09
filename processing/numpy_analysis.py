import numpy as np

from collectors.selenium_scraper import scrape_with_selenium


def analyze_book_prices(books):
    prices = np.array([
        float(book["price"].replace("£", "").strip())
        for book in books
    ])

    if prices.size == 0:
        print("No prices available for analysis.")
        return

    print("\n--- NumPy Book Price Analysis ---")
    print("Total books:", prices.size)
    print("Average price:", round(np.mean(prices), 2))
    print("Minimum price:", round(np.min(prices), 2))
    print("Maximum price:", round(np.max(prices), 2))
    print("Median price:", round(np.median(prices), 2))
    print("Total price:", round(np.sum(prices), 2))


if __name__ == "__main__":
    print("Scraping books using Selenium...")
    title, books = scrape_with_selenium()

    print("Books collected:", len(books))
    analyze_book_prices(books)
