print("\n--- Task 5 ---")
with open("my_story.txt", "r") as file:
    content = file.read()
    words = content.split()
    print(f"Total Words in my_story.txt: {len(words)}")
    print("Words:", words)