import os
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import translator


class TranslatorTests(unittest.TestCase):
    def test_empty_text_raises(self):
        with self.assertRaises(ValueError):
            translator.translate_text("   ", "en", "hi")

    def test_same_language_returns_input(self):
        self.assertEqual(translator.translate_text("hello", "en", "en"), "hello")

    @patch("translator.GoogleTranslator")
    def test_translate_calls_api(self, mock_cls):
        mock_cls.return_value.translate.return_value = "नमस्ते"
        self.assertEqual(translator.translate_text("hello", "en", "hi"), "नमस्ते")
        mock_cls.assert_called_with(source="en", target="hi")

    @patch("translator.GoogleTranslator")
    def test_api_error_wrapped(self, mock_cls):
        mock_cls.return_value.translate.side_effect = Exception("boom")
        with self.assertRaises(RuntimeError):
            translator.translate_text("hello", "en", "hi")


if __name__ == "__main__":
    unittest.main()
