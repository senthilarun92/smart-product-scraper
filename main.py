from collectors.books_scraper import scrape_books
from collectors.api_collector import scrape_api_data
from collectors.selenium_scraper import scrape_with_selenium

from processing.data_cleaner import clean_books
from processing.api_cleaner import clean_api_data
from processing.numpy_analysis import analyze_book_prices

from exports.export_data import export_books
from exports.api_export import export_api_data
from exports.selenium_export import export_selenium_data

from database.db_connection import get_connection
from database.db_operations import upsert_books
from config.logger import setup_logger


logger = setup_logger()


def run_main_scraper():
    conn = None

    try:
        logger.info("Main scraping workflow started")

        print("\nScraping books using Requests...")
        raw_data = scrape_books()
        print("Books scraped:", len(raw_data))

        print("\nCleaning book data...")
        df = clean_books(raw_data)
        print("Clean records:", len(df))

        print("\nExporting book data...")
        export_books(df)

        print("\nConnecting to PostgreSQL...")
        conn = get_connection()

        upsert_books(conn, df)

        logger.info("Main scraping workflow completed")
        print("\nPostgreSQL workflow completed successfully!")

    except Exception:
        logger.exception("Main scraping workflow failed")
        print("\nWorkflow failed. Check logs/app.log")

    finally:
        if conn is not None:
            conn.close()
            logger.info("PostgreSQL connection closed")


def main():
    print("\n===== WEB DATA INTELLIGENCE =====")
    print("1. Requests + BeautifulSoup + PostgreSQL")
    print("2. API + JSON + CSV/Excel")
    print("3. Selenium + XPath + CSV/Excel")
    print("4. NumPy Price Analysis")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ").strip()

    try:
        if choice == "1":
            run_main_scraper()

        elif choice == "2":
            export_api_data()

        elif choice == "3":
            export_selenium_data()

        elif choice == "4":
            print("\nRunning NumPy price analysis...")
            _, books = scrape_with_selenium()
            analyze_book_prices(books)

        elif choice == "5":
            print("Application closed.")

        else:
            print("Invalid choice. Select 1 to 5.")

    except Exception:
        logger.exception("Application execution failed")
        print("\nApplication failed. Check logs/app.log")


if __name__ == "__main__":
    main()
