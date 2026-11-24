class Wallet:
    def __init__(self, initial_balance=0):
        self.__balance = initial_balance  # private

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid! Amount must be positive")
            return
        self.__balance += amount
        print(f"Deposited: {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid! Amount must be positive")
            return
        if amount > self.__balance:
            print("Insufficient balance!")
            return
        self.__balance -= amount
        print(f"Withdrawn: {amount}")

    @property
    def balance(self):
        return self.__balance 

w = Wallet(1000)
w.deposit(500)
w.withdraw(200)
print("Balance:", w.balance)

