print("\n--- Task 4 ---")
# Pela dummy input.txt banaviye
with open("input.txt", "w") as f:
    f.write("Hello, this is a dummy file.\n")
    f.write("This is for testing copy.\n")

with open("input.txt", "r") as source:
    content = source.read()

with open("copy.txt", "w") as dest:
    dest.write(content)

print("Copy Done! copy.txt created.... ")

with open("copy.txt", "r") as file:
    print(file.read())