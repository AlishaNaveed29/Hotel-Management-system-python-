import unittest


# ---------------- LOGIC FUNCTION ----------------
def validate_room(room_no, room_type, price):
    if not room_no or not room_type or not price:
        return "All fields are required"

    if not room_no.isdigit():
        return "Room number must be numeric"

    try:
        float(price)
    except ValueError:
        return "Price must be a number"

    return "OK"


# ---------------- UNIT TEST ----------------
class TestRoomValidation(unittest.TestCase):

    def test_valid_room(self):
        result = validate_room("101", "Single", "2500")
        self.assertEqual(result, "OK")

    def test_missing_field(self):
        result = validate_room("", "Single", "2500")
        self.assertEqual(result, "All fields are required")

    def test_invalid_room_number(self):
        result = validate_room("A12", "Double", "3000")
        self.assertEqual(result, "Room number must be numeric")

    def test_invalid_price(self):
        result = validate_room("102", "Suite", "abc")
        self.assertEqual(result, "Price must be a number")


# ---------------- RUN TESTS ----------------
if __name__ == "__main__":
    unittest.main()