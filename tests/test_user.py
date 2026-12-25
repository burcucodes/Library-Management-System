from library_app.book import Book, Magazine, Novel
from library_app.user import User

alice = User("Alice", "pass123")
bob = User("Bob", "secret456")

novel = Novel("N-1", "1984", "George Orwell", 1949, "Dystopia")
magazine = Magazine("M-2", "National Geographic", "Editorial", 2026, 12)
book = Book("B-3", "Clean Architecture", "Robert C. Martin", 2017)

# 1. Successful borrow
assert alice.borrow_book(novel) is True
assert novel in alice.list_borrowed_books()
assert novel.is_borrowed is True
assert novel.borrowed_by is alice

# 2. Another user cannot borrow an already borrowed book
assert bob.borrow_book(novel) is False
assert novel not in bob.list_borrowed_books()
assert novel.borrowed_by is alice

# 3. A user cannot borrow the same book twice
assert alice.borrow_book(novel) is False
assert len(alice.borrowed_books) == 1

# 4. Another user cannot return someone else's book
assert bob.return_book(novel) is False
assert novel in alice.borrowed_books

# 5. Cannot return an unborrowed book
assert alice.return_book(book) is False

# 6. Successful return
assert alice.return_book(novel) is True
assert novel.is_borrowed is False
assert novel.borrowed_by is None

# 7. Serialization
alice.borrow_book(magazine)

assert alice.to_dict() == {
    "name": "Alice",
    "password": "pass123",
    "borrowed_book_ids": ["M-2"],
}

print("All User + Book integration tests passed!")