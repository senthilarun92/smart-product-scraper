from pathlib import Path

from collectors.api_collector import scrape_api_data
from processing.api_cleaner import clean_api_data
from config.logger import setup_logger


logger = setup_logger()


def export_api_data():
    try:
        logger.info("API workflow started")

        print("Fetching API data...")
        raw_data = scrape_api_data()
        logger.info("API fetch completed: %s records", len(raw_data))
        print("Raw records:", len(raw_data))

        print("\nCleaning API data...")
        df = clean_api_data(raw_data)
        logger.info("API cleaning completed: %s records", len(df))
        print("Clean records:", len(df))

        export_dir = Path("exports")
        export_dir.mkdir(exist_ok=True)

        csv_path = export_dir / "api_posts.csv"
        excel_path = export_dir / "api_posts.xlsx"

        df.to_csv(csv_path, index=False, encoding="utf-8")
        df.to_excel(excel_path, index=False)

        logger.info("API CSV export completed: %s", csv_path)
        logger.info("API Excel export completed: %s", excel_path)

        print("\nAPI workflow completed successfully!")
        print("CSV:", csv_path)
        print("Excel:", excel_path)

    except Exception:
        logger.exception("API workflow failed")
        print("\nAPI workflow failed. Check logs/app.log")


if __name__ == "__main__":
    export_api_data()
