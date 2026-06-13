import requests

url = "http://books.toscrape.com/index.html"

response = requests.get(url)

if response.status_code == 200:
    data = response.content

    print(data[0])