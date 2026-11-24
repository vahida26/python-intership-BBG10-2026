class Stack:
    def __init__(self):
        self.__items = []  # private list

    def push(self, item):
        self.__items.append(item)
        print(f"Pushed: {item}")

    def pop(self):
        if not self.__items:
            print("Stack is empty!")
            return None
        item = self.__items.pop()
        print(f"Popped: {item}")
        return item

    def __str__(self):
        return f"Stack: {self.__items}"

s = Stack()
s.push(10)
s.push(20)
s.push(30)
print(s)  # Stack: [10, 20, 30]
s.pop()   # 30 
print(s)  # Stack: [10, 20]