import requests

url = input("Enter website URL (e.g. https://www.github.com): ")

try:
    response = requests.get(url, timeout=5)

    if response.status_code == 200:
        print("Website is Online")
    else:
        print("Website is Offline")
        print("Status Code:", response.status_code)

except requests.exceptions.RequestException:
    print("Website is Offline") 