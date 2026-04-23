import unittest
def validate_password(pw):
    """
    Checks password against all validation rules.
    Returns: True if valid, string error message if invalid.
    """
    if len(pw) < 5:
        return "Password must be at least 5 characters long"

    if len(pw) > 12:
        return "Password must not exceed 12 characters"

    has_digit = False
    for ch in pw:
        if ch.isdigit():
            has_digit = True
            break
    if not has_digit:
        return "Password must contain at least one number"

    has_letter = False
    for ch in pw:
        if ch.isalpha():
            has_letter = True
            break
    if not has_letter:
        return "Password must contain at least one letter"
    
    return True # All checks passed
# --- 8. Unit Testing (unittest) ---
class TestLoginValidation(unittest.TestCase):
    # 8. Writing test cases
    def test_valid_password(self):
        """Test a password that meets all criteria."""
        result = validate_password("Pass123word")
        self.assertEqual(result, True, f"Expected True, got {result}") # 8. assertEqual()

    def test_too_short(self):
        """Test minimum length rule."""
        result = validate_password("p1A")
        expected_error = "Password must be at least 5 characters long"
        self.assertEqual(result, expected_error)

    def test_too_long(self):
        """Test maximum length rule."""
        result = validate_password("Password123456")
        expected_error = "Password must not exceed 12 characters"
        self.assertEqual(result, expected_error)

    def test_no_digit(self):
        """Test missing digit rule."""
        result = validate_password("PasswordA")
        expected_error = "Password must contain at least one number"
        self.assertEqual(result, expected_error)

    def test_no_letter(self):
        """Test missing letter rule."""
        result = validate_password("1234567")
        expected_error = "Password must contain at least one letter"
        self.assertEqual(result, expected_error)

# Run the tests
if __name__ == '__main__':
    unittest.main()