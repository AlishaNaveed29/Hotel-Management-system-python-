import unittest
import datetime


# --------------------------------------------------------
# FUNCTION: calculate_nights
# --------------------------------------------------------
# Calculates number of nights between check-in and check-out.
# Ensures minimum of 1 night.
# --------------------------------------------------------
def calculate_nights(checkin, checkout):
    nights = (checkout - checkin).days
    return nights if nights >= 1 else 1


# --------------------------------------------------------
# FUNCTION: calculate_total
# --------------------------------------------------------
# Calculates total bill amount.
# Handles invalid numeric input safely.
# --------------------------------------------------------
def calculate_total(price, nights, extra):
    try:
        price = float(price)
        nights = int(nights)
        extra = float(extra)
    except ValueError:
        return "Invalid numeric input"

    return price * nights + extra


# --------------------------------------------------------
# UNIT TEST CLASS
# --------------------------------------------------------
class TestBillingLogic(unittest.TestCase):

    # ---------------------------
    # NIGHTS CALCULATION TESTS
    # ---------------------------
    def test_valid_nights(self):
        checkin = datetime.date(2025, 1, 1)
        checkout = datetime.date(2025, 1, 4)
        self.assertEqual(calculate_nights(checkin, checkout), 3)

    def test_minimum_one_night(self):
        checkin = datetime.date(2025, 1, 1)
        checkout = datetime.date(2025, 1, 1)
        self.assertEqual(calculate_nights(checkin, checkout), 1)

    # ---------------------------
    # TOTAL CALCULATION TESTS
    # ---------------------------
    def test_valid_total(self):
        total = calculate_total(5000, 2, 1000)
        self.assertEqual(total, 11000)

    def test_zero_extra(self):
        total = calculate_total(5000, 2, 0)
        self.assertEqual(total, 10000)

    def test_invalid_numeric_input(self):
        result = calculate_total("abc", 2, 0)
        self.assertEqual(result, "Invalid numeric input")


# --------------------------------------------------------
# MAIN EXECUTION
# --------------------------------------------------------
if __name__ == "__main__":
    unittest.main()
