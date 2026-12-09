import pandas as pd
import pg8000

df = pd.read_csv("exports/books_data.csv")

conn = pg8000.connect(
    host="localhost",
    port=5432,
    database="web_scraper_db",
    user="postgres",
    password=input("Enter PostgreSQL password: ")
)

try:
    cursor = conn.cursor()

    cursor.executemany(
        """
        INSERT INTO books (name, price, rating, availability)
        VALUES (%s, %s, %s, %s)
        """,
        df[["name", "price", "rating", "availability"]].itertuples(index=False, name=None)
    )

    conn.commit()
    print(f"Successfully inserted {len(df)} books into PostgreSQL!")

except Exception as error:
    conn.rollback()
    print("Database insertion failed:", error)

finally:
    cursor.close()
    conn.close()
