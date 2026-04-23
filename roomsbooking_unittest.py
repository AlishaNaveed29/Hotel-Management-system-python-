import unittest
import datetime


def validate_booking_dates(checkin, checkout):
    if not checkin or not checkout:
        return "All fields required"

    if checkout <= checkin:
        return "Checkout must be after checkin"

    return "OK"


class TestBookingDateLogic(unittest.TestCase):

    def test_valid_dates(self):
        checkin = datetime.date(2025, 1, 1)
        checkout = datetime.date(2025, 1, 5)
        self.assertEqual(
            validate_booking_dates(checkin, checkout),
            "OK"
        )

    def test_same_day_checkout(self):
        checkin = datetime.date(2025, 1, 1)
        checkout = datetime.date(2025, 1, 1)
        self.assertEqual(
            validate_booking_dates(checkin, checkout),
            "Checkout must be after checkin"
        )

    def test_checkout_before_checkin(self):
        checkin = datetime.date(2025, 1, 5)
        checkout = datetime.date(2025, 1, 1)
        self.assertEqual(
            validate_booking_dates(checkin, checkout),
            "Checkout must be after checkin"
        )

    def test_missing_dates(self):
        self.assertEqual(
            validate_booking_dates(None, None),
            "All fields required"
        )


if __name__ == "__main__":
    unittest.main()
