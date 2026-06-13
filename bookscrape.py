import requests
from bs4 import BeautifulSoup
import pandas as pd


url = "http://books.toscrape.com/index.html"

response = requests.get(url)

soup = BeautifulSoup(response.content ,"html.parser")

cards= soup.select(".product_pod")

# print(cards[0])

all_books = []

for card in cards:
    title = card.select_one("h3 a").text

    price = card.select_one(".price_color").text

    # print(price)

    book_item = {
        "title" : title,
        "price" : price.replace('£','')
    }

    all_books.append(book_item)

# print(all_books)

df = pd.DataFrame(all_books)

# df.to_csv("scraped_books.csv")
df.to_excel("scraped_books.xlsx",index=False)

# print("-----Preview Data----")
# print(df.head())

# df['price'] = df['price'].str.replace('£','').astype(float)

# average_price = df["price"].mean

# print(average_price)

