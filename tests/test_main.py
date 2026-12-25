
import unittest
from unittest.mock import patch

import main
from library_app.library import Library
from library_app.user import User


class TestMainMenu(unittest.TestCase):

    def setUp(self):
        self.library = Library("Community Library")
        self.user = User("Alice", "pass123")

    @patch("builtins.input", side_effect=["invalid", "5"])
    @patch("library_app.library.storage.save_library")
    def test_invalid_choice_does_not_crash(self, mock_save, mock_input):
        main.run_menu(self.library, self.user)

        mock_save.assert_called_once()

    @patch("builtins.input", side_effect=["5", "5"])
    @patch("library_app.library.storage.save_library",
           side_effect=[Exception("Save error"), None])
    def test_failed_save_stays_in_menu(self, mock_save, mock_input):
        main.run_menu(self.library, self.user)

        self.assertEqual(mock_save.call_count, 2)


if __name__ == "__main__":
    unittest.main()
