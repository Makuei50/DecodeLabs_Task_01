import unittest
from password_strength_checker import check_password

class TestPasswordStrength(unittest.TestCase):

    def test_too_short_is_weak(self):
        self.assertEqual(check_password("Ab1!")["strength"], "WEAK")

    def test_common_password_is_weak(self):
        self.assertEqual(check_password("password1")["strength"], "WEAK")

    def test_medium_password(self):
        self.assertEqual(check_password("Str0ngP@ss!")["strength"], "MEDIUM")

    def test_strong_password(self):
        self.assertEqual(check_password("Sup3rSecure#2026")["strength"], "STRONG")

    def test_all_lowercase_long_is_not_strong(self):
        result = check_password("thisislongbutplain")
        self.assertNotEqual(result["strength"], "STRONG")

if __name__ == "__main__":
    unittest.main()