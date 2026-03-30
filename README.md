# Montreal Restaurant Scraper


![Python](https://img.shields.io/badge/Python-3.x-blue)
![Web Scraping](https://img.shields.io/badge/Web-Scraping-green)
![BeautifulSoup](https://img.shields.io/badge/Library-BeautifulSoup-orange)

A Python web scraping project that collects restaurant data in Montreal from Yellow Pages Canada.

This project automatically extracts restaurant names and addresses and stores them in a CSV dataset.

---

## Project Overview

This project demonstrates how web scraping can be used to collect real-world data from an online directory.

The scraper navigates multiple result pages from Yellow Pages Canada and extracts information for each restaurant listing.

The collected data is saved into a CSV file for further analysis or visualization.

---

## Data Collected

The scraper extracts the following information:

- Restaurant Name
- Address

The dataset contains over **200 restaurants in Montreal**.

---

## Technologies Used

- Python
- requests
- BeautifulSoup
- CSV

---

## Project Structure

```
montreal_restaurant_scraper
│
├── restaurants_scraper.py
├── montreal_restaurants.csv
└── README.md
```

---

## How the Scraper Works

1. Sends a request to Yellow Pages Montreal restaurant listings.
2. Parses the HTML using BeautifulSoup.
3. Extracts the restaurant name and address.
4. Iterates through multiple pages.
5. Saves the data to a CSV file.

---

## How to Run

Run the script using:

```
python3 restaurants_scraper.py
```

The script will generate:

```
montreal_restaurants.csv
```

which contains the scraped restaurant data.

---

## Example Output

| Name | Address |
|-----|-----|
| Restaurant Example | 123 Rue Example, Montreal |
| Restaurant Test | 456 Boulevard Test, Montreal |

---

## Possible Improvements

Future improvements could include:

- Extracting restaurant phone numbers
- Extracting ratings
- Scraping more pages automatically
- Visualizing restaurants on a map
- Performing data analysis

---
## Installation

Clone the repository:

git clone https://github.com/Nada-ch12/Montreal_restaurant_scraper.git

Navigate to the project folder:

cd Montreal_restaurant_scraper

Install required libraries:

pip install requests beautifulsoup4



## How to Run

Run the scraper with:

python restaurants_scraper.py

The script will collect restaurant data and store it in a CSV file.



## Author

Nada Chiki  
Computer Science student at Université de Montréal interested in software development, data extraction and web scraping using Python.
