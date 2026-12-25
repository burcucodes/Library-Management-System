
import unittest

from library_app.book import Novel, Magazine
from library_app.user import User


class TestUser(unittest.TestCase):

    def setUp(self):
        self.user = User("Alice", "pass123")
        self.novel = Novel(
            "N001",
            "1984",
            "George Orwell",
            1949,
            "Dystopia"
        )

    def test_create_user(self):
        self.assertEqual(self.user.name, "Alice")
        self.assertEqual(self.user.password, "pass123")
        self.assertEqual(self.user.borrowed_books, [])

    def test_user_can_borrow_book(self):
        result = self.user.borrow_book(self.novel)

        self.assertTrue(result)
        self.assertIn(self.novel, self.user.borrowed_books)
        self.assertIs(self.novel.borrowed_by, self.user)

    def test_user_can_borrow_magazine(self):
        magazine = Magazine(
            "M001",
            "Science",
            "Editorial Team",
            2026,
            4
        )

        result = self.user.borrow_book(magazine)

        self.assertTrue(result)
        self.assertIn(magazine, self.user.borrowed_books)

    def test_user_cannot_borrow_same_book_twice(self):
        self.user.borrow_book(self.novel)

        result = self.user.borrow_book(self.novel)

        self.assertFalse(result)
        self.assertEqual(len(self.user.borrowed_books), 1)

    def test_user_cannot_borrow_book_borrowed_by_another_user(self):
        another_user = User("Bob", "secret456")
        another_user.borrow_book(self.novel)

        result = self.user.borrow_book(self.novel)

        self.assertFalse(result)
        self.assertNotIn(self.novel, self.user.borrowed_books)

    def test_user_cannot_borrow_none(self):
        result = self.user.borrow_book(None)

        self.assertFalse(result)
        self.assertEqual(self.user.borrowed_books, [])

    def test_user_can_return_book(self):
        self.user.borrow_book(self.novel)

        result = self.user.return_book(self.novel)

        self.assertTrue(result)
        self.assertNotIn(self.novel, self.user.borrowed_books)
        self.assertIsNone(self.novel.borrowed_by)

    def test_user_cannot_return_unborrowed_book(self):
        result = self.user.return_book(self.novel)

        self.assertFalse(result)

    def test_another_user_cannot_return_book(self):
        another_user = User("Bob", "secret456")
        self.user.borrow_book(self.novel)

        result = another_user.return_book(self.novel)

        self.assertFalse(result)
        self.assertIn(self.novel, self.user.borrowed_books)

    def test_list_borrowed_books_returns_string(self):
        self.user.borrow_book(self.novel)

        result = self.user.list_borrowed_books()

        self.assertIsInstance(result, str)
        self.assertIn("1984", result)
        self.assertIn("N001", result)

    def test_list_empty_borrowed_books(self):
        result = self.user.list_borrowed_books()

        self.assertIsInstance(result, str)
        self.assertIn("no borrowed books", result.lower())

    def test_to_dict(self):
        self.user.borrow_book(self.novel)

        result = self.user.to_dict()

        self.assertEqual(result["name"], "Alice")
        self.assertEqual(result["password"], "pass123")
        self.assertEqual(result["borrowed_books"], ["N001"])

    def test_to_dict_with_empty_borrowed_books(self):
        result = self.user.to_dict()

        self.assertEqual(result["borrowed_books"], [])

    def test_to_dict_with_dictionary_book(self):
        user = User(
            "Bob",
            "secret456",
            borrowed_books=[
                {"book_id": "B001", "title": "The Hobbit"}
            ]
        )

        result = user.to_dict()

        self.assertEqual(result["borrowed_books"], ["B001"])


if __name__ == "__main__":
    unittest.main()
