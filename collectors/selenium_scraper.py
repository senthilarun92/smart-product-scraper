from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from urllib.parse import urljoin


def scrape_with_selenium():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)
    all_books = []
    current_url = "https://books.toscrape.com/"

    try:
        while current_url:
            driver.get(current_url)

            book_elements = driver.find_elements(
                By.XPATH,
                "//article[contains(@class, 'product_pod')]"
            )

            for book in book_elements:
                name = book.find_element(
                    By.XPATH, ".//h3/a"
                ).get_attribute("title")

                price = book.find_element(
                    By.XPATH,
                    ".//p[contains(@class, 'price_color')]"
                ).text

                all_books.append({
                    "name": name,
                    "price": price
                })

            next_buttons = driver.find_elements(
                By.CSS_SELECTOR,
                "li.next a"
            )

            if next_buttons:
                next_href = next_buttons[0].get_attribute("href")
                current_url = urljoin(current_url, next_href)
            else:
                current_url = None

        return driver.title, all_books

    finally:
        driver.quit()


if __name__ == "__main__":
    title, books = scrape_with_selenium()

    print("Website title:", title)
    print("Total books collected:", len(books))
    print("First book:", books[0] if books else "No books found")
    print("Last book:", books[-1] if books else "No books found")
