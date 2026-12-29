
import unittest

from source.visit_manager import VisitManager


class FakeParticipantManager:

    def find_participant(self, participant_id):
        if participant_id == "P001":
            return {
                "participant_id": "P001",
                "status": "Enrolled"
            }

        if participant_id == "P002":
            return {
                "participant_id": "P002",
                "status": "Registered"
            }

        return None


class TestScheduleVisits(unittest.TestCase):

    def setUp(self):
        self.participant_manager = FakeParticipantManager()
        self.visit_manager = VisitManager(
            self.participant_manager
        )

    # Test a valid visit schedule
    def test_valid_schedule(self):
        visits = self.visit_manager.schedule_visits(
            "P001", [0, 7, 28], "2027-01-01", 3
        )

        self.assertEqual(len(visits), 3)
        self.assertEqual(visits[0]["visit_id"], "V001")
        self.assertEqual(visits[0]["visit_number"], 1)
        self.assertEqual(visits[0]["scheduled_date"], "2027-01-01")
        self.assertEqual(visits[1]["scheduled_date"], "2027-01-08")
        self.assertEqual(visits[2]["scheduled_date"], "2027-01-29")
        self.assertEqual(visits[0]["window_start"], "2026-12-29")
        self.assertEqual(visits[0]["window_end"], "2027-01-04")
        self.assertEqual(visits[0]["status"], "Scheduled")



    # Test an unknown participant
    def test_unknown_participant(self):
        with self.assertRaises(ValueError):
            self.visit_manager.schedule_visits(
                "P999", [0, 7], "2027-01-01", 3
            )

    # Test a participant who is not enrolled
    def test_registered_participant(self):
        with self.assertRaises(ValueError):
            self.visit_manager.schedule_visits(
                "P002", [0, 7], "2027-01-01", 3
            )

    # Test duplicate schedules
    def test_existing_schedule(self):
        self.visit_manager.schedule_visits(
            "P001", [0, 7], "2027-01-01", 3
        )

        with self.assertRaises(ValueError):
            self.visit_manager.schedule_visits(
                "P001", [0, 14], "2027-01-01", 3
            )

    # Test the minimum number of visits
    def test_one_visit(self):
        visits = self.visit_manager.schedule_visits(
            "P001", [0], "2027-01-01", 3
        )
        self.assertEqual(len(visits), 1)

    # Test the maximum number of visits
    def test_twelve_visits(self):
        visits = self.visit_manager.schedule_visits(
            "P001", list(range(12)), "2027-01-01", 3
        )
        self.assertEqual(len(visits), 12)

    # Test too many visits
    def test_thirteen_visits(self):
        with self.assertRaises(ValueError):
            self.visit_manager.schedule_visits(
                "P001", list(range(13)), "2027-01-01", 3
            )

    # Test an empty schedule
    def test_empty_schedule(self):
        with self.assertRaises(ValueError):
            self.visit_manager.schedule_visits(
                "P001", [], "2027-01-01", 3
            )

    # Test negative visit days
    def test_negative_day(self):
        with self.assertRaises(ValueError):
            self.visit_manager.schedule_visits(
                "P001", [-1, 7], "2027-01-01", 3
            )

    # Test duplicate visit days
    def test_duplicate_days(self):
        with self.assertRaises(ValueError):
            self.visit_manager.schedule_visits(
                "P001", [0, 7, 7], "2027-01-01", 3
            )

    # Test unordered visit days
    def test_unordered_days(self):
        with self.assertRaises(ValueError):
            self.visit_manager.schedule_visits(
                "P001", [0, 14, 7], "2027-01-01", 3
            )

    # Test the minimum visit window
    def test_zero_window(self):
        visits = self.visit_manager.schedule_visits(
            "P001", [0], "2027-01-01", 0
        )

        self.assertEqual(
            visits[0]["window_start"], "2027-01-01"
        )
        self.assertEqual(
            visits[0]["window_end"], "2027-01-01"
        )

    # Test the maximum visit window
    def test_fourteen_day_window(self):
        visits = self.visit_manager.schedule_visits(
            "P001", [0], "2027-01-01", 14
        )

        self.assertEqual(
            visits[0]["window_start"], "2026-12-18"
        )
        self.assertEqual(
            visits[0]["window_end"], "2027-01-15"
        )

    # Test a visit window above the maximum
    def test_fifteen_day_window(self):
        with self.assertRaises(ValueError):
            self.visit_manager.schedule_visits(
                "P001", [0], "2027-01-01", 15
            )

    # Test a negative visit window
    def test_negative_window(self):
        with self.assertRaises(ValueError):
            self.visit_manager.schedule_visits(
                "P001", [0], "2027-01-01", -1
            )

    # Test an invalid start date
    def test_invalid_start_date(self):
        with self.assertRaises(ValueError):
            self.visit_manager.schedule_visits(
                "P001", [0], "2027-02-30", 3
            )

    # Test non-integer visit days
    def test_decimal_visit_day(self):
        with self.assertRaises(ValueError):
            self.visit_manager.schedule_visits(
                "P001", [0, 7.5], "2027-01-01", 3
            )

    # Test non-integer window
    def test_decimal_window(self):
        with self.assertRaises(ValueError):
            self.visit_manager.schedule_visits(
                "P001", [0], "2027-01-01", 3.5
            )

if __name__ == "__main__":
    unittest.main()
