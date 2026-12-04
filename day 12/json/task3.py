import requests

def get_post_details(post_id):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    response = requests.get(url)
    return response.json()

# Test with post_id = 12
result = get_post_details(12)
print(result)
print("--- Clean Print ---")
print("Title:", result['title'])
print("Body:", result['body'])