from scraper import scrape_books
from save_data import save_json
from config import OUTPUT_FILE


print("Starting scraper...")

books = scrape_books()

print("Total books scraped:", len(books))

save_json(books, OUTPUT_FILE)

print("Finished.")