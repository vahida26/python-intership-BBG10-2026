import requests
from bs4 import BeautifulSoup

url = "https://github.com"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# 1. Main Title Text
title = soup.find("h1").text
print("Title:", title)

# 2. Link ni Destination URL
link = soup.find("a")
print("Link URL:", link['href'])


