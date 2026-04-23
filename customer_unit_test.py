import unittest
import re

def validate_customer(name, mobile, email, cnic):
    if not all([name, mobile, email, cnic]):
        return "All fields are required"

    if not (mobile.isdigit() and len(mobile) == 11):
        return "Mobile number must be 11 digits"

    if not re.match(r"^\d{5}-\d{7}-\d$", cnic):
        return "Enter valid CNIC (e.g., 35202-1234567-9)"

    if "@" not in email or "." not in email.split("@")[-1]:
        return "Invalid Email format"

    return "OK"



class TestCustomerValidation(unittest.TestCase):

    def test_valid_customer(self):
        result = validate_customer(
            "John Doe", "03001234567", "john@mail.com", "35202-1234567-9"
        )
        self.assertEqual(result, "OK")

    def test_missing_field(self):
        result = validate_customer(
            "", "03001234567", "john@mail.com", "35202-1234567-9"
        )
        self.assertEqual(result, "All fields are required")

    def test_invalid_mobile(self):
        result = validate_customer(
            "John", "123", "john@mail.com", "35202-1234567-9"
        )
        self.assertEqual(result, "Mobile number must be 11 digits")

    def test_invalid_cnic(self):
        result = validate_customer(
            "John", "03001234567", "john@mail.com", "11111-11111"
        )
        self.assertEqual(result, "Enter valid CNIC (e.g., 35202-1234567-9)")

    def test_invalid_email(self):
        result = validate_customer(
            "John", "03001234567", "johnmail.com", "35202-1234567-9"
        )
        self.assertEqual(result, "Invalid Email format")


if __name__ == "__main__":
    unittest.main()