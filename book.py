class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self._pages = pages  # Encapsulated attribute

    def read(self):
        print(f"Reading '{self.title}' by {self.author}.")

    def get_pages(self):
        return self._pages

class EBook(Book):
    def __init__(self, title, author, pages, file_size):
        super().__init__(title, author, pages)
        self.file_size = file_size

    def read(self):
        print(f"Reading '{self.title}' on your device. File size: {self.file_size}MB.")

# Example usage:
book1 = Book("1984", "George Orwell", 328)
ebook1 = EBook("Digital Fortress", "Dan Brown", 356, 2)

book1.read()
ebook1.read()
print(f"Pages in ebook: {ebook1.get_pages()}")