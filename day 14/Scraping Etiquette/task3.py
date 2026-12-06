import requests

url = "https://httpbin.org/headers"

# Send our custom name
headers = {
    "User-Agent": "MyStudyBot/1.0"
}

response = requests.get(url, headers=headers)
data = response.json()

print("Server received our User-Agent:")
print(data['headers']['User-Agent'])

# Proof: If server received it, print True
if data['headers']['User-Agent'] == "MyStudyBot/1.0":
    print("correctly received our custom User-Agent header!")