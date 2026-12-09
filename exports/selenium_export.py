from pathlib import Path
import pandas as pd

from collectors.selenium_scraper import scrape_with_selenium
from config.logger import setup_logger


logger = setup_logger()


def export_selenium_data():
    try:
        logger.info("Selenium workflow started")
        print("Scraping using Selenium...")

        title, books = scrape_with_selenium()

        logger.info("Selenium scraping completed: %s records", len(books))
        df = pd.DataFrame(books)

        export_dir = Path("exports")
        export_dir.mkdir(exist_ok=True)

        csv_path = export_dir / "selenium_books.csv"
        excel_path = export_dir / "selenium_books.xlsx"

        df.to_csv(csv_path, index=False, encoding="utf-8")
        df.to_excel(excel_path, index=False)

        logger.info("Selenium CSV export completed: %s", csv_path)
        logger.info("Selenium Excel export completed: %s", excel_path)

        print("\nSelenium export completed successfully!")
        print("Website:", title)
        print("Total records:", len(df))
        print("CSV:", csv_path)
        print("Excel:", excel_path)

    except Exception:
        logger.exception("Selenium workflow failed")
        print("\nSelenium workflow failed. Check logs/app.log")


if __name__ == "__main__":
    export_selenium_data()
