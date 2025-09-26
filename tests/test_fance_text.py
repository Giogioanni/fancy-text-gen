import unittest
from src.main import fancy_text

class TestFancyText(unittest.TestCase):
    def test_bold(self):
        self.assertTrue(fancy_text("ABC", "bold").isprintable())
        self.assertNotEqual(fancy_text("ABC", "bold"), "ABC")

    def test_italic(self):
        self.assertTrue(fancy_text("abc", "italic").isprintable())
        self.assertNotEqual(fancy_text("abc", "italic"), "abc")

    def test_monospace(self):
        self.assertTrue(fancy_text("123", "monospace").isprintable())
        self.assertNotEqual(fancy_text("123", "monospace"), "123")

    def test_invalid_style(self):
        with self.assertRaises(ValueError):
            fancy_text("test", "unknown")

if __name__ == "__main__":
    unittest.main()