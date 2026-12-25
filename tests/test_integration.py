
import unittest

from library_app.book import Novel
from library_app.user import User


class TestBookUserIntegration(unittest.TestCase):

    def setUp(self):
        self.user = User("Alice", "pass123")

        self.book = Novel(
            "N-1",
            "1984",
            "George Orwell",
            1949,
            "Dystopia"
        )

    def test_user_can_borrow_book(self):
        result = self.user.borrow_book(self.book)

        self.assertTrue(result)
        self.assertIn(self.book, self.user.list_borrowed_books())
        self.assertTrue(self.book.is_borrowed)
        self.assertIs(self.book.borrowed_by, self.user)

    def test_another_user_cannot_borrow_same_book(self):
        another_user = User("Bob", "secret456")

        self.user.borrow_book(self.book)

        result = another_user.borrow_book(self.book)

        self.assertFalse(result)
        self.assertNotIn(
            self.book,
            another_user.list_borrowed_books()
        )
        self.assertIs(self.book.borrowed_by, self.user)


if __name__ == "__main__":
    unittest.main()
