"""Beginner web-scraping example with Scrapling.

Fetches quotes and their authors from quotes.toscrape.com — a public
practice website made for learning web scraping — prints them, and
saves them to an Excel file (quotes.xlsx).

Usage:
    python quotes_scraper.py
"""

from openpyxl import Workbook
from scrapling.fetchers import Fetcher

URL = "https://quotes.toscrape.com/"
OUTPUT_FILE = "quotes.xlsx"


def main() -> None:
    page = Fetcher.get(URL)
    print(f"Fetched ({page.status})")

    rows = []
    for quote in page.css(".quote"):
        text = quote.css(".text::text").get()
        author = quote.css(".author::text").get()
        if text and author:
            rows.append((text.strip(), author.strip()))
            print(f"{text.strip()} — {author.strip()}")

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Quotes"
    sheet.append(["Quote", "Author"])
    for row in rows:
        sheet.append(list(row))
    workbook.save(OUTPUT_FILE)

    print(f"\nSaved {len(rows)} quotes to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
