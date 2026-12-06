# Task 3: count_calls decorator
def count_calls(func):
    count = 0
    def wrapper():
        nonlocal count
        count += 1
        print(f"Call {count}")
        func()
    return wrapper

print("Displaying Menu...")
@count_calls
def display_menu():
    print("Displaying Menu...")

display_menu()
display_menu()
display_menu()