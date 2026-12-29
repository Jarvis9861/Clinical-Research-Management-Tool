
import unittest

from source.visit_manager import VisitManager


class FakeParticipantManager:

    def find_participant(self, participant_id):
        return {
            "participant_id": participant_id,
            "status": "Enrolled"
        }


class TestV2BranchCoverage(unittest.TestCase):

    def setUp(self):
        self.manager = VisitManager(
            FakeParticipantManager()
        )

        visits = self.manager.schedule_visits(
            "P001", [7], "2027-01-01", 3
        )

        self.visit = visits[0]
        self.visit_id = self.visit["visit_id"]

    # Cover the non-standard ISO date branch
    def test_non_standard_iso_date(self):

        with self.assertRaisesRegex(
            ValueError, "Use YYYY-MM-DD"
        ):
            self.manager.check_visit_window(
                self.visit_id, "20270108"
            )

    # Cover invalid date input type
    def test_invalid_date_type(self):

        with self.assertRaisesRegex(
            ValueError, "Invalid actual date"
        ):
            self.manager.check_visit_window(
                self.visit_id, None
            )

    # Check that V2 does not modify the visit
    def test_visit_remains_unchanged(self):

        original = self.visit.copy()

        result = self.manager.check_visit_window(
            self.visit_id, "2027-01-08"
        )

        self.assertEqual(result, "On time")
        self.assertEqual(self.visit, original)


if __name__ == "__main__":
    unittest.main()
