import requests
import json
from bs4 import BeautifulSoup


BASE_URL = "http://quotes.toscrape.com"


def get_soup(url):
    response = requests.get(url)
    response.raise_for_status()
    return BeautifulSoup(response.text, "lxml")


def scrape_quotes():
    quotes = []
    authors_links = set()

    page_url = "/page/1/"

    while page_url:
        soup = get_soup(BASE_URL + page_url)

        for quote_block in soup.select(".quote"):
            quote_text = quote_block.select_one(".text").get_text(strip=True)
            author = quote_block.select_one(".author").get_text(strip=True)
            tags = [tag.get_text(strip=True) for tag in quote_block.select(".tags .tag")]

            quotes.append({
                "tags": tags,
                "author": author,
                "quote": quote_text
            })

            author_link = quote_block.select_one("span a")["href"]
            authors_links.add(author_link)

        next_button = soup.select_one(".next a")
        page_url = next_button["href"] if next_button else None

    return quotes, authors_links


def scrape_authors(authors_links):
    authors = []

    for link in authors_links:
        soup = get_soup(BASE_URL + link)

        fullname = soup.select_one(".author-title").get_text(strip=True)
        born_date = soup.select_one(".author-born-date").get_text(strip=True)
        born_location = soup.select_one(".author-born-location").get_text(strip=True)
        description = soup.select_one(".author-description").get_text(strip=True)

        authors.append({
            "fullname": fullname,
            "born_date": born_date,
            "born_location": born_location,
            "description": description
        })

    return authors


def save_json(filename, data):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def main():
    quotes, authors_links = scrape_quotes()
    authors = scrape_authors(authors_links)

    save_json("qoutes.json", quotes)
    save_json("authors.json", authors)

    print(f"Saved {len(quotes)} quotes to qoutes.json")
    print(f"Saved {len(authors)} authors to authors.json")


if __name__ == "__main__":
    main()