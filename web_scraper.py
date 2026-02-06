# web_scraper.py
"""
A simple web scraper for 'Books to Scrape' (http://books.toscrape.com/).
Steps:
1. Fetch HTML content using requests.
2. Parse HTML using BeautifulSoup.
3. Identify HTML tags and attributes.
4. Extract text, links, and tables.
5. Store extracted data into CSV file.
6. Handle missing tags safely.
7. Follow ethical scraping practices.
"""

import requests
from bs4 import BeautifulSoup
import csv

# Target URL (scrape-friendly demo site)
URL = "http://books.toscrape.com/"

def fetch_html(url):
    """Fetch HTML content safely."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise error for bad status
        return response.text
    except requests.RequestException as e:
        print(f"Error fetching {url}: {e}")
        return None

def parse_html(html):
    """Parse HTML using BeautifulSoup."""
    return BeautifulSoup(html, "html.parser")

def extract_data(soup):
    """Extract book titles, prices, and links."""
    data = []
    books = soup.find_all("article", class_="product_pod")
    
    for book in books:
        title_tag = book.find("h3").find("a")
        price_tag = book.find("p", class_="price_color")
        link_tag = book.find("h3").find("a")
        
        # Handle missing tags safely
        title = title_tag["title"] if title_tag and title_tag.has_attr("title") else "N/A"
        price = price_tag.get_text(strip=True) if price_tag else "N/A"
        link = link_tag["href"] if link_tag and link_tag.has_attr("href") else "N/A"
        
        data.append([title, price, link])
    
    return data

def save_to_csv(data, filename="books.csv"):
    """Store extracted data into CSV file."""
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Title", "Price", "Link"])
        writer.writerows(data)
    print(f"Data saved to {filename}")

def main():
    html = fetch_html(URL)
    if html:
        soup = parse_html(html)
        data = extract_data(soup)
        save_to_csv(data)

if __name__ == "__main__":
    main()