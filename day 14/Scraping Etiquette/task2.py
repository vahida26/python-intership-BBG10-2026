import requests
import time

urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/2",
    "https://jsonplaceholder.typicode.com/posts/3"
]

for url in urls:
    response = requests.get(url)
    print(f"URL: {url} -> Status: {response.status_code}")
    
    # Wait exactly 2 seconds before next request
    print("Waiting 2 seconds...")
    time.sleep(2)
print("All requests completed successfully.")
print("Done! All 3 requests complete.")