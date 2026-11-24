class Inventory:
    def __init__(self):
        self.items = ["Pen", "Book", "Laptop"]

    def __len__(self):
        return len(self.items)

    def __getitem__(self, index):
        return self.items[index]

inv = Inventory()
print("Total items:", len(inv))  # 3
print("Item 1:", inv[0])  # Pen
print("Item 2:", inv[2])  # Laptop
