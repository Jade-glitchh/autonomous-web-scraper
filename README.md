# Autonomous Web Scraper & Data Extractor

## Project Overview

A Python-based web scraping project that automatically extracts book listings and detailed product information from [Books to Scrape](https://books.toscrape.com/).

The scraper navigates multiple catalogue pages, visits individual book pages, extracts structured information, and saves the collected data into a CSV file.

## Features

- Multi-page web scraping with automatic pagination.
- Extraction of book titles, prices, availability, ratings and product URLs.
- Individual product-page extraction, including UPC, product type, tax information, review count and descriptions.
- HTML parsing using BeautifulSoup.
- HTTP request handling with configurable timeouts.
- Automatic retries with exponential backoff.
- Handling of HTTP 429 and common server errors.
- Request rate limiting to reduce unnecessary server load.
- Error handling and logging.
- CSV export using Pandas.

## Technologies Used

- Python
- Requests
- BeautifulSoup
- Pandas
- urllib3

## Project Structure

```text
web_scraper/
│
├── main.py
├── scraper.py
├── parser.py
├── details.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── output/
│ └── books.csv
│
└── logs/
└── scraper.log
```

## Installation and Setup

1. Clone the repository.
2. Navigate into the project directory.
3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Running the Project

Execute:

```bash
python main.py
```

The scraper collects the data and saves the resulting CSV file in the `output/` directory.

## Output Dataset

The resulting CSV contains listing information and additional product-level information for each book.

### Listing Information

- Title
- Price
- Availability
- Rating
- Book URL

### Product Information

- UPC
- Product Type
- Price Excluding Tax
- Price Including Tax
- Tax
- Availability
- Number of Reviews
- Description

## Reliability and Error Handling

The scraper implements:

- HTTP retries for selected request failures.
- Exponential backoff between retry attempts.
- Respect for server-provided `Retry-After` instructions.
- A delay between page requests.
- Exception handling and logging for failed requests and parsing operations.

## Limitations

- The project currently targets Books to Scrape.
- Website layout changes may require updates to the parsing logic.
- Individual product-page extraction increases execution time because of request delays.
- Retry behaviour depends on the server response and configured retry conditions.

## Data Source

[Books to Scrape](https://books.toscrape.com/) — a demonstration website intended for web scraping practice.