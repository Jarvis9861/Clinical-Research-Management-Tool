
import unittest

from source.visit_manager import VisitManager


class FakeParticipantManager:

    def find_participant(self, participant_id):
        return {
            "participant_id": participant_id,
            "status": "Enrolled"
        }


class TestV1BranchCoverage(unittest.TestCase):

    def setUp(self):
        self.manager = VisitManager(
            FakeParticipantManager()
        )

    # Cover the invalid schedule type branch
    def test_invalid_schedule_type(self):
        with self.assertRaisesRegex(
            ValueError, "Schedule days must be a list"
        ):
            self.manager.schedule_visits(
                "P001", "0,7,28", "2027-01-01", 3
            )

        self.assertEqual(len(self.manager.visits), 0)

    # Cover the non-standard date format branch
    def test_non_standard_date_format(self):
        with self.assertRaisesRegex(
            ValueError, "Use YYYY-MM-DD"
        ):
            self.manager.schedule_visits(
                "P001", [0, 7], "20270101", 3
            )

        self.assertEqual(len(self.manager.visits), 0)

    # Cover the date overflow exception
    def test_date_overflow(self):
        with self.assertRaisesRegex(
            ValueError, "outside the supported range"
        ):
            self.manager.schedule_visits(
                "P001", [0, 1], "9999-12-31", 0
            )

        self.assertEqual(len(self.manager.visits), 0)

    # Cover scheduling for a different participant
    def test_different_participant(self):
        self.manager.schedule_visits(
            "P001", [0, 7], "2027-01-01", 3
        )

        visits = self.manager.schedule_visits(
            "P002", [0, 14], "2027-01-01", 3
        )

        self.assertEqual(visits[0]["visit_id"], "V003")
        self.assertEqual(visits[1]["visit_id"], "V004")
        self.assertEqual(len(self.manager.visits), 4)


if __name__ == "__main__":
    unittest.main()
