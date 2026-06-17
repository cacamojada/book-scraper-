from bs4 import BeautifulSoup
import requests
import csv
import time

def scrape_books(url):
    try:
        response = requests.get(url, timeout=10)
        response.encoding = 'utf-8'
    except requests.exceptions.RequestException as e:
        print(f"Failed to fetch {url}: {e}")
        return []
    soup = BeautifulSoup(response.text, 'html.parser')
    books = soup.find_all('article', class_='product_pod')

    results = []
    for book in books:
        title = book.find('h3').find('a')['title']
        price = book.find('p', class_='price_color').text
        results.append((title, price))
    return results

all_books = []
for page in range(1, 51):
    time.sleep(0.5)
    if page == 1:
        url = "https://books.toscrape.com/"
    else:
        url = f"https://books.toscrape.com/catalogue/page-{page}.html"
    all_books += scrape_books(url)

with open('books.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Title', 'Price'])
    for title, price in all_books:
        writer.writerow([title, price])

print(f"Saved {len(all_books)} books to books.csv")