def upsert_books(conn, df):
    cursor = conn.cursor()

    try:
        # Backfill URLs for existing records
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

        # Create unique index
        cursor.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS unique_product_url
            ON books (product_url)
            WHERE product_url IS NOT NULL
        """)

        # Insert new products or update existing products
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

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
