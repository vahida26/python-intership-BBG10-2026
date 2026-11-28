print("\n--- Task 2 ---")
with open("my_story.txt", "r") as file:
    for line in file:
        clean_line = line.strip()  # remove \n 
        print(f"{clean_line}  |  Length: {len(clean_line)}")