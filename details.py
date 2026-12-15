
from bs4 import BeautifulSoup


def extract_book_details(html):
    soup = BeautifulSoup(html, "html.parser")

    product_info = {}

    table = soup.find("table", class_="table table-striped")

    if table:
        for row in table.find_all("tr"):
            header = row.find("th")
            value = row.find("td")

            if header and value:
                product_info[header.text.strip()] = value.text.strip()

    description = soup.find("div", id="product_description")

    if description:
        description_text = description.find_next_sibling("p")
        product_info["description"] = (
            description_text.text.strip() if description_text else None
        )
    else:
        product_info["description"] = None

    return product_info
