import requests

url = "https://jsonplaceholder.typicode.com/todos"

response = requests.get(url)
todos = response.json()

print("Total todos:", len(todos))
print("--- First 5 Todos ---")

for todo in todos[:5]:
    print(f"ID: {todo['id']}, Title: {todo['title']}, Completed: {todo['completed']}")