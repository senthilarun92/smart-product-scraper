import requests
import pandas as pd
import pg8000
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://books.toscrape.com/"
next_url = BASE_URL
all_books = []

# 1. Scrape all books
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
    next_url = urljoin(next_url, next_button["href"]) if next_button else None

# 2. Export files
df = pd.DataFrame(all_books)

df.to_csv("exports/books_data.csv", index=False)
df.to_excel("exports/books_data.xlsx", index=False)

print("Total books scraped:", len(df))
print("CSV and Excel exports completed!")

# 3. Connect to PostgreSQL
conn = pg8000.connect(
    host="localhost",
    port=5432,
    database="web_scraper_db",
    user="postgres",
    password=input("Enter PostgreSQL password: ")
)

try:
    cursor = conn.cursor()

    # 4. Backfill product URLs for existing records
    for row in df.itertuples(index=False):
        cursor.execute(
            """
            UPDATE books
            SET product_url = %s
            WHERE id = (
                SELECT id
                FROM books
                WHERE name = %s
                  AND price = %s
                  AND product_url IS NULL
                ORDER BY id
                LIMIT 1
            )
            """,
            (row.product_url, row.name, row.price)
        )

    # 5. Create unique index for product URLs
    cursor.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS unique_product_url
        ON books (product_url)
        WHERE product_url IS NOT NULL
    """)

    # 6. Insert new products or update existing products
    for row in df.itertuples(index=False):
        cursor.execute(
            """
            INSERT INTO books
                (name, price, rating, availability, product_url)
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (product_url)
            WHERE product_url IS NOT NULL
            DO UPDATE SET
                name = EXCLUDED.name,
                price = EXCLUDED.price,
                rating = EXCLUDED.rating,
                availability = EXCLUDED.availability
            """,
            (
                row.name,
                row.price,
                row.rating,
                row.availability,
                row.product_url
            )
        )

    conn.commit()

    print("Database UPSERT completed successfully!")
    print("Existing products updated and new products inserted!")

except Exception as error:
    conn.rollback()
    print("Database error:", error)

finally:
    cursor.close()
    conn.close()