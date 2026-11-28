print("\n--- Task 3 ---")
with open("my_story.txt", "a") as file:
    file.write("2026-11-24\n")

with open("my_story.txt", "r") as file:
    print(file.read())