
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


class TestRecordVisit(unittest.TestCase):

    def setUp(self):
        self.participants = FakeParticipantManager()
        self.manager = VisitManager(self.participants)

        self.visits = self.manager.schedule_visits(
            "P001", [7, 14], "2027-01-01", 3
        )

        self.visit = self.visits[0]
        self.visit_id = self.visit["visit_id"]
        self.today = "2027-01-31"

    # Record a visit on time
    def test_record_on_time(self):
        result = self.manager.record_visit(
            self.visit_id, "2027-01-08", self.today
        )

        self.assertEqual(result["status"], "Completed")
        self.assertEqual(result["actual_date"], "2027-01-08")
        self.assertFalse(result["protocol_deviation"])

    # Record an early visit within the window
    def test_record_early(self):
        result = self.manager.record_visit(
            self.visit_id, "2027-01-06", self.today
        )

        self.assertFalse(result["protocol_deviation"])

    # Record a late visit within the window
    def test_record_late(self):
        result = self.manager.record_visit(
            self.visit_id, "2027-01-10", self.today
        )

        self.assertFalse(result["protocol_deviation"])

    # Record a visit outside the lower boundary
    def test_record_too_early(self):
        result = self.manager.record_visit(
            self.visit_id, "2027-01-04", self.today
        )

        self.assertTrue(result["protocol_deviation"])
        self.assertEqual(result["status"], "Completed")

    # Record a visit outside the upper boundary
    def test_record_too_late(self):
        result = self.manager.record_visit(
            self.visit_id, "2027-01-12", self.today
        )

        self.assertTrue(result["protocol_deviation"])
        self.assertEqual(result["status"], "Completed")

    # Reject an unknown visit
    def test_unknown_visit(self):
        with self.assertRaises(ValueError):
            self.manager.record_visit(
                "V999", "2027-01-08", self.today
            )

    # Reject a completed visit
    def test_completed_visit(self):
        self.visit["status"] = "Completed"

        with self.assertRaises(ValueError):
            self.manager.record_visit(
                self.visit_id, "2027-01-08", self.today
            )

    # Reject a missed visit
    def test_missed_visit(self):
        self.visit["status"] = "Missed"

        with self.assertRaises(ValueError):
            self.manager.record_visit(
                self.visit_id, "2027-01-08", self.today
            )

    # Reject a locked visit
    def test_locked_visit(self):
        self.visit["locked"] = True

        with self.assertRaises(ValueError):
            self.manager.record_visit(
                self.visit_id, "2027-01-08", self.today
            )

    # Reject a withdrawn participant
    def test_withdrawn_participant(self):
        self.participants.participant["status"] = "Withdrawn"

        with self.assertRaises(ValueError):
            self.manager.record_visit(
                self.visit_id, "2027-01-08", self.today
            )

    # Reject a future visit date
    def test_future_date(self):
        with self.assertRaises(ValueError):
            self.manager.record_visit(
                self.visit_id, "2027-02-01", self.today
            )

    # Reject a date before enrolment
    def test_before_enrolment(self):
        with self.assertRaises(ValueError):
            self.manager.record_visit(
                self.visit_id, "2026-12-31", self.today
            )

    # Allow a visit on the enrolment date
    def test_on_enrolment_date(self):
        result = self.manager.record_visit(
            self.visit_id, "2027-01-01", self.today
        )

        self.assertEqual(result["status"], "Completed")

    # Allow a visit on today's date
    def test_on_current_date(self):
        result = self.manager.record_visit(
            self.visit_id, self.today, self.today
        )

        self.assertEqual(result["status"], "Completed")

    # Reject visits recorded out of order
    def test_previous_visit_scheduled(self):
        second_id = self.visits[1]["visit_id"]

        with self.assertRaises(ValueError):
            self.manager.record_visit(
                second_id, "2027-01-15", self.today
            )

    # Allow recording after the previous visit is completed
    def test_previous_visit_completed(self):
        self.manager.record_visit(
            self.visit_id, "2027-01-08", self.today
        )

        result = self.manager.record_visit(
            self.visits[1]["visit_id"],
            "2027-01-15",
            self.today
        )

        self.assertEqual(result["status"], "Completed")

    # Allow recording after the previous visit is missed
    def test_previous_visit_missed(self):
        self.visit["status"] = "Missed"

        result = self.manager.record_visit(
            self.visits[1]["visit_id"],
            "2027-01-15",
            self.today
        )

        self.assertEqual(result["status"], "Completed")

    # Reject an invalid calendar date
    def test_invalid_date(self):
        with self.assertRaises(ValueError):
            self.manager.record_visit(
                self.visit_id, "2027-02-30", self.today
            )

    # Reject an incorrect date format
    def test_invalid_date_format(self):
        with self.assertRaises(ValueError):
            self.manager.record_visit(
                self.visit_id, "08/01/2027", self.today
            )

    # Reject a missing enrolment date
    def test_missing_enrolment_date(self):
        del self.participants.participant["enrolment_date"]

        with self.assertRaises(ValueError):
            self.manager.record_visit(
                self.visit_id, "2027-01-08", self.today
            )

    # Check rejected visits remain unchanged
    def test_rejected_visit_unchanged(self):
        original = self.visit.copy()

        with self.assertRaises(ValueError):
            self.manager.record_visit(
                self.visit_id, "2027-02-01", self.today
            )

        self.assertEqual(self.visit, original)


if __name__ == "__main__":
    unittest.main()
