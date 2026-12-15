
import requests
import time
import logging
from parser import parse_books
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from details import extract_book_details


def create_session():

    session = requests.Session()

    retry_strategy = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"],
        respect_retry_after_header=True
    )

    adapter = HTTPAdapter(max_retries=retry_strategy)
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    return session


def scrape_books(url):
    all_books = []
    session = create_session()

    while url:
        try:
            response = session.get(url, timeout=10)
            response.encoding = "utf-8"
            response.raise_for_status()

        except requests.exceptions.RequestException as e:
            print(f"Request failed for {url}: {e}")
            raise

        page_books = parse_books(response.text, url)

        for book in page_books:
            try:
                detail_response = session.get(
                    book["book_url"],
                    timeout=10
                )
                detail_response.encoding = "utf-8"
                detail_response.raise_for_status()

                details = extract_book_details(detail_response.text)
                book.update(details)

                time.sleep(1)

            except requests.exceptions.RequestException:
                logging.exception(
                    "Failed to extract details for %s: %s",
                    book["title"],
                    book["book_url"]
                )
                print(f"Failed to extract details for {book['title']}: {e}")

        all_books.extend(page_books)

        soup = BeautifulSoup(response.text, "html.parser")

        next_link = soup.find("li", class_="next")

        if next_link:
            next_url = next_link.find("a")["href"]
            url = urljoin(url, next_url)
        else:
            url = None

        if url:
            time.sleep(0.2)

    return all_books
