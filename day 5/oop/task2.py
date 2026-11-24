class Counter:
    total_count = 0  # class attribute

    def __init__(self):
        Counter.total_count += 1

    @classmethod
    def get_total(cls):
        return cls.total_count

c1 = Counter()
c2 = Counter()
c3 = Counter()
print("Total Counters:", Counter.get_total())
