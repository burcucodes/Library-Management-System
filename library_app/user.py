class User:
    def __init__(self, name: str, password: str, borrowed_books=None):
        self.name = name
        self.password = password
        self.borrowed_books = list(borrowed_books) if borrowed_books is not None else []

    def borrow_book(self, book) -> bool:
        if book is None or book in self.borrowed_books:
            return False
        if getattr(book, "is_borrowed", False) or getattr(book, "borrowed_by", None) is not None:
            return False

        if book.borrow(self):
            self.borrowed_books.append(book)
            return True
        return False

    def return_book(self, book) -> bool:
        if book is None or book not in self.borrowed_books:
            return False
        if getattr(book, "borrowed_by", None) is not self:
            return False

        if book.return_book():
            self.borrowed_books.remove(book)
            return True
        return False

    def list_borrowed_books(self) -> list:
        return list(self.borrowed_books)

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "password": self.password,
            "borrowed_book_ids": [
                getattr(book, "book_id", None) for book in self.borrowed_books
            ],
        }