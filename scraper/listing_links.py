from bs4 import BeautifulSoup
from scraper.fetch import fetch

BASE_URL = "https://www.zameen.com/Houses_Property/Lahore-1-{}.html"

def collect_links(start=1, end=10):
    links = []

    for page in range(start, end + 1):
        print(f"Collecting links from page {page}")
        html = fetch(BASE_URL.format(page))
        soup = BeautifulSoup(html, "html.parser")

        cards = soup.find_all("a", class_="d870ae17")
        for c in cards:
            href = c.get("href")
            print(href)
            if href:
                links.append("https://www.zameen.com" + href)

    return list(set(links))  # deduplicate
