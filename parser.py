from urllib.parse import urljoin
from bs4 import BeautifulSoup
def parse_books(html, page_url):
    soup = BeautifulSoup(html, "html.parser")
    books = soup.find_all("article", class_="product_pod")

    book_records = []
    
    for book in books:
        try:
            title = book.h3.a["title"]
            price = book.find("p", class_="price_color").text
            availability = book.find("p", class_="instock availability").text.strip()
            rating = book.p["class"][1]
            book_url = urljoin(page_url, book.h3.a["href"])
                    
            book_data = {
                "title": title,
                "price": price,
                "availability": availability,
                "rating": rating,
                "book_url": book_url
            }
        
            book_records.append(book_data)

        except(AttributeError, IndexError, KeyError, TypeError, ValueError) as e:
            print(f"Skipping a book due to parsing error: {e}")
            continue
        
    return book_records
