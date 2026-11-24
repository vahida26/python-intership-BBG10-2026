class Money:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def _check_currency(self, other):
        if self.currency != other.currency:
            raise ValueError(f"Cannot compare {self.currency} with {other.currency}")

    def __lt__(self, other):
        self._check_currency(other)
        return self.amount < other.amount

    def __gt__(self, other):
        self._check_currency(other)
        return self.amount > other.amount

m1 = Money(100, "INR")
m2 = Money(200, "INR")
m3 = Money(50, "USD")
print("m1 < m2 ?", m1 < m2)  # True
print("m1 > m2 ?", m1 > m2)  # False
# print(m1 < m3)  # ValueError 
