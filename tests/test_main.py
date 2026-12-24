import unittest
from unittest.mock import MagicMock, patch

import main


class TestMainMenu(unittest.TestCase):
    @patch("builtins.input", side_effect=["9", "5"])
    def test_invalid_choice_does_not_crash(self, mock_input):
        library = MagicMock()
        user = MagicMock()
        main.main_menu(library, user)
        library.save.assert_called_once()

    @patch("builtins.input", side_effect=["5", "5"])
    def test_failed_save_stays_in_menu(self, mock_input):
        library = MagicMock()
        library.save.side_effect = [OSError("disk full"), None]
        main.main_menu(library, MagicMock())
        self.assertEqual(library.save.call_count, 2)


if __name__ == "__main__":
    unittest.main()