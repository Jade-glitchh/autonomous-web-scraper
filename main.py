
import logging
import pandas as pd
from pathlib import Path
from scraper import scrape_books

URL = "https://books.toscrape.com/"

# Configure logging
Path("logs").mkdir(exist_ok=True)

logging.basicConfig(
    filename="logs/scraper.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():

    try:
        logging.info("Scraping started.")

        books = scrape_books(URL)

        if not books:
            logging.warning("No books were extracted.")
            return

        logging.info(f"Successfully extracted {len(books)} books.")

        df = pd.DataFrame(books)

        output_dir = Path("output")
        output_dir.mkdir(parents=True, exist_ok=True)

        df.to_csv(
            output_dir / "books.csv",
            index=False,
            encoding="utf-8-sig"
        )

        logging.info("CSV file saved successfully.")
        print(f"Total books extracted: {len(books)}")
        print("Data saved successfully!")

    except Exception:
        logging.exception("Scraping pipeline failed.")
        print("Scraping failed. Check logs/scraper.log for details.")


if __name__ == "__main__":
    main()
