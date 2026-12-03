
import unittest
from password_analyzer import analyze_password


class TestPasswordAnalyzer(unittest.TestCase):

    def test_empty_password(self):
        result = analyze_password("")
        self.assertEqual(result["strength"], "Weak")

    def test_password_length(self):
        result = analyze_password("HelloWorld123!")
        self.assertEqual(result["length"], 14)

    def test_uppercase(self):
        result = analyze_password("HELLO123!")
        self.assertTrue(result["uppercase"])

    def test_lowercase(self):
        result = analyze_password("hello123!")
        self.assertTrue(result["lowercase"])

    def test_numbers(self):
        result = analyze_password("Password123")
        self.assertTrue(result["numbers"])

    def test_special_characters(self):
        result = analyze_password("Password!")
        self.assertTrue(result["special"])


if __name__ == "__main__":
    unittest.main()
