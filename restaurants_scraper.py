import requests
from bs4 import BeautifulSoup
import csv
import time

base_url = "https://www.yellowpages.ca/search/si/{}/restaurants/Montreal%2C+QC"

headers = {
    "User-Agent": "Mozilla/5.0"
}

data = []

# nombre de pages à scraper
pages = 6   # ~35 restaurants par page

for page in range(1, pages + 1):

    url = base_url.format(page)
    print("Scraping page:", page)

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    restaurants = soup.find_all("div", class_="listing__content__wrapper")

    for r in restaurants:

        name_tag = r.find("a", class_="listing__name--link")
        address_tag = r.find("span", class_="listing__address--full")

        name = name_tag.text.strip() if name_tag else "N/A"
        address = address_tag.text.strip() if address_tag else "N/A"

        data.append([name, address])

    time.sleep(2)  # éviter de spammer le site

print("Total restaurants trouvés:", len(data))

with open("montreal_restaurants.csv", "w", newline="", encoding="utf-8") as f:

    writer = csv.writer(f)
    writer.writerow(["Name", "Address"])

    for row in data:
        writer.writerow(row)

print("CSV créé avec succès.")