import string
import unittest

from fancy_text import STYLES, fancy_text, plain_text


class TestFancyText(unittest.TestCase):
    def test_every_letter_and_number_turns_back(self):
        text = string.ascii_letters + string.digits
        for style in STYLES:
            with self.subTest(style=style):
                self.assertEqual(plain_text(fancy_text(text, style)), text)

    def test_every_letter_changes(self):
        for style in STYLES:
            for letter in string.ascii_letters:
                self.assertNotEqual(fancy_text(letter, style), letter)

    def test_italic_h(self):
        self.assertEqual(fancy_text("the", "italic"), "𝑡ℎ𝑒")

    def test_other_characters_stay_the_same(self):
        for style in STYLES:
            self.assertEqual(fancy_text("é ñ ! 😀", style), "é ñ ! 😀")

    def test_invalid_style(self):
        with self.assertRaises(ValueError):
            fancy_text("test", "unknown")


if __name__ == "__main__":
    unittest.main()
