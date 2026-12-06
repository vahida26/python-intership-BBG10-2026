# Task 4: only_positive decorator
def only_positive(func):
    def wrapper(a, b):
        if a < 0 or b < 0:
            print("Negative input not allowed")
            return None
        else:
            print("Positive inputs received")
        return func(a, b)
    return wrapper

@only_positive
def add(a, b):
    return a + b

print(add(5, 3))
print(add(5, 2))
print(add(-1, 4))