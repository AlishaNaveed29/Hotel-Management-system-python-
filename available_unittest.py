import unittest


def build_room_filter_query(room_type, status):
    query = "SELECT room_no, room_type, price, status FROM rooms WHERE 1=1"
    params = []

    if room_type != "All":
        query += " AND room_type = ?"
        params.append(room_type)

    if status != "All":
        query += " AND status = ?"
        params.append(status)

    return query, params

class TestAvailableRoomsLogic(unittest.TestCase):

    def test_no_filters(self):
        query, params = build_room_filter_query("All", "All")
        self.assertEqual(
            query,
            "SELECT room_no, room_type, price, status FROM rooms WHERE 1=1"
        )
        self.assertEqual(params, [])

    def test_filter_by_room_type(self):
        query, params = build_room_filter_query("Single", "All")
        self.assertEqual(
            query,
            "SELECT room_no, room_type, price, status FROM rooms WHERE 1=1 AND room_type = ?"
        )
        self.assertEqual(params, ["Single"])

    def test_filter_by_status(self):
        query, params = build_room_filter_query("All", "Available")
        self.assertEqual(
            query,
            "SELECT room_no, room_type, price, status FROM rooms WHERE 1=1 AND status = ?"
        )
        self.assertEqual(params, ["Available"])

    def test_filter_by_room_type_and_status(self):
        query, params = build_room_filter_query("Deluxe", "Booked")
        self.assertEqual(
            query,
            "SELECT room_no, room_type, price, status FROM rooms WHERE 1=1 AND room_type = ? AND status = ?"
        )
        self.assertEqual(params, ["Deluxe", "Booked"])


if __name__ == "__main__":
    unittest.main()