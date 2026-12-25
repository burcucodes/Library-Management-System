
import unittest

from library_app.book import Novel, Magazine
from library_app.user import User


class TestBookUserIntegration(unittest.TestCase):

    def setUp(self):
        # Create two users
        self.user = User("Alice", "pass123")
        self.another_user = User("Bob", "secret456")

        # Create test books
        self.novel = Novel(
            "N-1",
            "1984",
            "George Orwell",
            1949,
            "Dystopia"
        )

        self.magazine = Magazine(
            "M-1",
            "National Geographic",
            "Editorial Team",
            2026,
            12
        )

    # 1. Successful borrowing
    def test_user_can_borrow_book(self):
        result = self.user.borrow_book(self.novel)

        self.assertTrue(result)

        # Check user's borrowed books list
        self.assertIn(self.novel, self.user.borrowed_books)

        # Check book status
        self.assertTrue(self.novel.is_borrowed)
        self.assertIs(self.novel.borrowed_by, self.user)

    # 2. Another user cannot borrow the same book
    def test_another_user_cannot_borrow_same_book(self):
        self.user.borrow_book(self.novel)

        result = self.another_user.borrow_book(self.novel)

        self.assertFalse(result)

        self.assertNotIn(
            self.novel,
            self.another_user.borrowed_books
        )

        self.assertIn(self.novel, self.user.borrowed_books)
        self.assertIs(self.novel.borrowed_by, self.user)

    # 3. A user cannot borrow the same book twice
    def test_user_cannot_borrow_same_book_twice(self):
        self.user.borrow_book(self.novel)

        result = self.user.borrow_book(self.novel)

        self.assertFalse(result)
        self.assertEqual(len(self.user.borrowed_books), 1)

    # 4. User can return their own borrowed book
    def test_user_can_return_borrowed_book(self):
        self.user.borrow_book(self.novel)

        result = self.user.return_book(self.novel)

        self.assertTrue(result)

        self.assertNotIn(self.novel, self.user.borrowed_books)
        self.assertFalse(self.novel.is_borrowed)
        self.assertIsNone(self.novel.borrowed_by)

    # 5. Another user cannot return someone else's book
    def test_another_user_cannot_return_borrowed_book(self):
        self.user.borrow_book(self.novel)

        result = self.another_user.return_book(self.novel)

        self.assertFalse(result)

        self.assertIn(self.novel, self.user.borrowed_books)
        self.assertNotIn(self.novel, self.another_user.borrowed_books)

        self.assertTrue(self.novel.is_borrowed)
        self.assertIs(self.novel.borrowed_by, self.user)

    # 6. User cannot return a book they have not borrowed
    def test_user_cannot_return_unborrowed_book(self):
        result = self.user.return_book(self.novel)

        self.assertFalse(result)
        self.assertNotIn(self.novel, self.user.borrowed_books)
        self.assertFalse(self.novel.is_borrowed)
        self.assertIsNone(self.novel.borrowed_by)

    # 7. Borrowed books are returned as a string
    def test_list_borrowed_books_returns_string(self):
        self.user.borrow_book(self.novel)

        result = self.user.list_borrowed_books()

        self.assertIsInstance(result, str)
        self.assertIn("1984", result)
        self.assertIn("N-1", result)

    # 8. Empty borrowed books list returns a message
    def test_empty_borrowed_books_returns_message(self):
        result = self.user.list_borrowed_books()

        self.assertIsInstance(result, str)
        self.assertIn("no borrowed books", result.lower())

    # 9. User can borrow different book types
    def test_user_can_borrow_novel_and_magazine(self):
        novel_result = self.user.borrow_book(self.novel)
        magazine_result = self.user.borrow_book(self.magazine)

        self.assertTrue(novel_result)
        self.assertTrue(magazine_result)

        self.assertEqual(len(self.user.borrowed_books), 2)
        self.assertIn(self.novel, self.user.borrowed_books)
        self.assertIn(self.magazine, self.user.borrowed_books)

        self.assertTrue(self.novel.is_borrowed)
        self.assertTrue(self.magazine.is_borrowed)


if __name__ == "__main__":
    unittest.main()
