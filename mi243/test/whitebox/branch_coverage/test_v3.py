
import unittest

from source.visit_manager import VisitManager


class FakeParticipantManager:

    def __init__(self):
        self.participant = {
            "participant_id": "P001",
            "status": "Enrolled",
            "enrolment_date": "2027-01-01"
        }

    def find_participant(self, participant_id):
        if participant_id == "P001":
            return self.participant
        return None


class TestV3BranchCoverage(unittest.TestCase):

    def setUp(self):
        self.participants = FakeParticipantManager()
        self.manager = VisitManager(self.participants)

        self.visit = self.manager.schedule_visits(
            "P001", [7], "2027-01-01", 3
        )[0]

        self.visit_id = self.visit["visit_id"]
        self.today = "2027-01-31"

    # Cover the missing participant branch
    def test_missing_participant(self):

        self.participants.participant = None

        with self.assertRaisesRegex(
            ValueError, "Participant does not exist"
        ):
            self.manager.record_visit(
                self.visit_id,
                "2027-01-08",
                self.today
            )

    # Cover the non-standard actual date branch
    def test_non_standard_actual_date(self):

        with self.assertRaisesRegex(
            ValueError, "Use YYYY-MM-DD"
        ):
            self.manager.record_visit(
                self.visit_id,
                "20270108",
                self.today
            )

    # Cover the non-standard current date branch
    def test_non_standard_today(self):

        with self.assertRaisesRegex(
            ValueError, "Use YYYY-MM-DD"
        ):
            self.manager.record_visit(
                self.visit_id,
                "2027-01-08",
                "20270131"
            )

    # Cover an invalid current date
    def test_invalid_today(self):

        with self.assertRaisesRegex(
            ValueError, "Invalid date"
        ):
            self.manager.record_visit(
                self.visit_id,
                "2027-01-08",
                "2027-02-30"
            )

    # Cover an invalid date input type
    def test_invalid_date_type(self):

        with self.assertRaisesRegex(
            ValueError, "Invalid date"
        ):
            self.manager.record_visit(
                self.visit_id,
                None,
                self.today
            )

    # Check that a completed visit cannot be recorded again
    def test_record_visit_twice(self):

        self.manager.record_visit(
            self.visit_id,
            "2027-01-08",
            self.today
        )

        original = self.visit.copy()

        with self.assertRaisesRegex(
            ValueError, "Only scheduled visits"
        ):
            self.manager.record_visit(
                self.visit_id,
                "2027-01-09",
                self.today
            )

        self.assertEqual(self.visit, original)


if __name__ == "__main__":
    unittest.main()
