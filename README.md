# Book Scraper

A Python web scraper that collects book titles and prices from [books.toscrape.com](https://books.toscrape.com), a site built for scraping practice. It crawls all 50 pages of the catalogue and exports the results to a CSV file.

## Features

- Scrapes every page of the catalogue (1,000 books total)
- Extracts book title and price for each item
- Handles network errors gracefully without crashing the whole script
- Adds a short delay between requests to avoid overloading the server
- Fixes character encoding so special characters (like £) display correctly
- Exports clean results to `books.csv`

## Requirements

- Python 3.x
- `requests`
- `beautifulsoup4`

Install dependencies:

```
pip install requests beautifulsoup4
```

## Usage

Run the script:

```
python scrape.py
```

This will create a `books.csv` file in the same folder, containing two columns: `Title` and `Price`.

## Example output

```
Title,Price
A Light in the Attic,£51.77
Tipping the Velvet,£53.74
Soumission,£50.10
...
```

## How it works

1. Loops through pages 1–50 of the catalogue.
2. For each page, sends a request and parses the HTML with BeautifulSoup.
3. Finds each book's container element and pulls out the title and price.
4. Collects all results and writes them to a CSV file.

## Notes

This project was built as a learning exercise in web scraping fundamentals: HTML parsing, pagination, error handling, and exporting data to CSV.
# book-scraper-
