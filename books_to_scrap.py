
from playwright.sync_api import sync_playwright


with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=False)
    page = browser.new_page()
    page.goto("https://books.toscrape.com/")
    page.wait_for_timeout(5000)
    book_titles = page.query_selector_all("h3 a")

    for book in book_titles:
        print(f'Book title: {book.get_attribute("title")}')
    
    browser.close()