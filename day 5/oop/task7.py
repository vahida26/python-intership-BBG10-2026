class Library:
    def __init__(self):
        self.__books = []  # private list

    def add_book(self, title):
        self.__books.append(title)
        print(f"Added: {title}")

    def remove_book(self, title):
        if title in self.__books:
            self.__books.remove(title)
            print(f"Removed: {title}")
        else:
            print(f"Not found: {title}")

    def list_books(self):
        print("Books in Library:")
        for book in self.__books:
            print(f"- {book}")

lib = Library()
lib.add_book("Python Basics")
lib.add_book("Harry Potter")
lib.list_books()
lib.remove_book("Harry Potter")
lib.list_books()
# lib.__books -> Error, bahar thi access na thay