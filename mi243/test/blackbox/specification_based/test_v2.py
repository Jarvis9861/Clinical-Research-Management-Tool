
import unittest

from source.visit_manager import VisitManager


class FakeParticipantManager:

    def find_participant(self, participant_id):
        return {
            "participant_id": participant_id,
            "status": "Enrolled"
        }


class TestCheckVisitWindow(unittest.TestCase):

    def setUp(self):
        self.manager = VisitManager(
            FakeParticipantManager()
        )

        visits = self.manager.schedule_visits(
            "P001", [7], "2027-01-01", 3
        )

        self.visit = visits[0]
        self.visit_id = self.visit["visit_id"]

    # Test a visit on its scheduled date
    def test_on_time(self):
        result = self.manager.check_visit_window(
            self.visit_id, "2027-01-08"
        )
        self.assertEqual(result, "On time")

    # Test an early visit within the window
    def test_early(self):
        result = self.manager.check_visit_window(
            self.visit_id, "2027-01-06"
        )
        self.assertEqual(result, "Early")

    # Test a late visit within the window
    def test_late(self):
        result = self.manager.check_visit_window(
            self.visit_id, "2027-01-10"
        )
        self.assertEqual(result, "Late")

    # Test a visit before the allowed window
    def test_too_early(self):
        result = self.manager.check_visit_window(
            self.visit_id, "2027-01-04"
        )
        self.assertEqual(result, "Too early")

    # Test a visit after the allowed window
    def test_too_late(self):
        result = self.manager.check_visit_window(
            self.visit_id, "2027-01-12"
        )
        self.assertEqual(result, "Too late")

    # Test the lower boundary
    def test_window_start(self):
        result = self.manager.check_visit_window(
            self.visit_id, "2027-01-05"
        )
        self.assertEqual(result, "Early")

    # Test the upper boundary
    def test_window_end(self):
        result = self.manager.check_visit_window(
            self.visit_id, "2027-01-11"
        )
        self.assertEqual(result, "Late")

    # Test a completed visit
    def test_completed_visit(self):
        self.visit["status"] = "Completed"

        with self.assertRaises(ValueError):
            self.manager.check_visit_window(
                self.visit_id, "2027-01-08"
            )

    # Test a missed visit
    def test_missed_visit(self):
        self.visit["status"] = "Missed"

        with self.assertRaises(ValueError):
            self.manager.check_visit_window(
                self.visit_id, "2027-01-08"
            )

    # Test an unknown visit
    def test_unknown_visit(self):
        with self.assertRaises(ValueError):
            self.manager.check_visit_window(
                "V999", "2027-01-08"
            )

    # Test an invalid date
    def test_invalid_date(self):
        with self.assertRaises(ValueError):
            self.manager.check_visit_window(
                self.visit_id, "2027-02-30"
            )

    # Test an incorrect date format
    def test_invalid_date_format(self):
        with self.assertRaises(ValueError):
            self.manager.check_visit_window(
                self.visit_id, "08/01/2027"
            )

    # Test a zero-day visit window
    def test_zero_day_window(self):
        manager = VisitManager(
            FakeParticipantManager()
        )

        visits = manager.schedule_visits(
            "P001", [0], "2027-01-08", 0
        )

        visit_id = visits[0]["visit_id"]

        self.assertEqual(
            manager.check_visit_window(
                visit_id, "2027-01-07"
            ),
            "Too early"
        )

        self.assertEqual(
            manager.check_visit_window(
                visit_id, "2027-01-08"
            ),
            "On time"
        )

        self.assertEqual(
            manager.check_visit_window(
                visit_id, "2027-01-09"
            ),
            "Too late"
        )


if __name__ == "__main__":
    unittest.main()
