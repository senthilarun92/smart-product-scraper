from collectors.books_scraper import scrape_books
from processing.data_cleaner import clean_books
from exports.export_data import export_books
from database.db_connection import get_connection
from database.db_operations import upsert_books
from config.logger import setup_logger


logger = setup_logger()


def main():
    conn = None

    try:
        logger.info("Project execution started")

        print("\nStarting book scraping...")
        raw_data = scrape_books()
        logger.info("Scraping completed: %s books", len(raw_data))
        print("Total books scraped:", len(raw_data))

        print("\nCleaning data...")
        df = clean_books(raw_data)
        logger.info("Data cleaning completed: %s records", len(df))
        print("Clean records:", len(df))

        print("\nExporting data...")
        export_books(df)
        logger.info("CSV and Excel exports completed")

        print("\nConnecting to PostgreSQL...")
        conn = get_connection()
        logger.info("PostgreSQL connection successful")

        upsert_books(conn, df)
        logger.info("Database UPSERT completed")

        print("\nProject execution completed successfully!")
        logger.info("Project execution completed successfully")

    except Exception:
        logger.exception("Project execution failed")
        print("\nProject execution failed. Check logs/app.log")

    finally:
        if conn is not None:
            conn.close()
            logger.info("Database connection closed")


if __name__ == "__main__":
    main()