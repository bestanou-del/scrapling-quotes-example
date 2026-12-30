# Scrapling Quotes Example

A small beginner-friendly web-scraping example in Python, built with
[Scrapling](https://github.com/D4Vinci/Scrapling).

It fetches quotes and their authors from
[quotes.toscrape.com](https://quotes.toscrape.com/) — a public practice
website made for learning web scraping — prints them in the terminal,
and saves them to an Excel file (`quotes.xlsx`) with two columns:
**Quote** and **Author**.

## What you need

- Python 3.10 or newer

## How to use it

1. Clone this repository and open a terminal in its folder:

   ```bash
   git clone <this-repository-url>
   cd scrapling-quotes-example
   ```

2. (Recommended) Create and activate a virtual environment:

   ```bash
   python -m venv scrapling-env
   ```

   On Windows:

   ```cmd
   scrapling-env\Scripts\activate
   ```

   On macOS / Linux:

   ```bash
   source scrapling-env/bin/activate
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   scrapling install
   ```

4. Run the scraper:

   ```bash
   python quotes_scraper.py
   ```

5. Open the generated `quotes.xlsx` file to see the results.

## How it works

- `Fetcher.get(URL)` downloads the page.
- `page.css(".quote")` selects every quote block on the page.
- Inside each block, `.text::text` gets the quote and
  `.author::text` gets the author's name.
- `openpyxl` writes the results into an Excel workbook.

To adapt this to another page, change `URL` and the CSS selectors —
but always check the site's terms of use and `robots.txt` first, scrape
politely (small volume, with delays), and only collect data you are
allowed to use.
