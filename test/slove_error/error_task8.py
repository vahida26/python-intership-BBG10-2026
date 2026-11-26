try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b
    print("Result:", result)#wrong print

except ValueError:
    print("Invalid input")

except ZeroDivisionError:
    print("cannot divide by zero")
    

