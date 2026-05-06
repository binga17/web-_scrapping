import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import re

from config import START_URL


def scrape_books():
    all_books = []

    page_url = START_URL
    page_number = 1
    book_id = 1

    session = requests.Session()

    while page_url is not None:
        print("Scraping page:", page_number)

        response = session.get(page_url)
        response.encoding = "utf-8"

        soup = BeautifulSoup(response.text, "html.parser")

        books = soup.select("article.product_pod")

        for book in books:
            book_link = book.select_one("h3 a")["href"]
            book_url = urljoin(page_url, book_link)

            book_response = session.get(book_url)
            book_response.encoding = "utf-8"

            book_soup = BeautifulSoup(book_response.text, "html.parser")

            title = book_soup.find("h1").get_text(strip=True)

            price = book_soup.select_one(".product_main .price_color").get_text(strip=True)

            availability = book_soup.select_one(".product_main .availability").get_text(strip=True)

            if "In stock" in availability:
                stock_status = "In stock"
            else:
                stock_status = "Out of stock"

            stock_match = re.search(r"\((\d+) available\)", availability)

            if stock_match:
                stock_available = int(stock_match.group(1))
            else:
                stock_available = 0

            rating_tag = book_soup.select_one(".product_main .star-rating")
            rating_word = rating_tag["class"][1]

            if rating_word == "One":
                rating = 1
            elif rating_word == "Two":
                rating = 2
            elif rating_word == "Three":
                rating = 3
            elif rating_word == "Four":
                rating = 4
            elif rating_word == "Five":
                rating = 5
            else:
                rating = None

            breadcrumb_links = book_soup.select("ul.breadcrumb li a")
            category = breadcrumb_links[-1].get_text(strip=True)

            description_heading = book_soup.select_one("#product_description")

            if description_heading:
                description = description_heading.find_next_sibling("p").get_text(strip=True)
            else:
                description = ""

            book_data = {
                "id": "book_" + str(book_id),
                "category": category,
                "title": title,
                "price": price,
                "stock_status": stock_status,
                "stock_available": stock_available,
                "rating": rating,
                "description": description,
                "book_url": book_url
            }

            all_books.append(book_data)

            book_id = book_id + 1

        next_button = soup.select_one("li.next a")

        if next_button:
            next_link = next_button["href"]
            page_url = urljoin(page_url, next_link)
            page_number = page_number + 1
        else:
            page_url = None

    return all_books