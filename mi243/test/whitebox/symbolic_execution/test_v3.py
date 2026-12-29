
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


class TestV3SymbolicExecution(unittest.TestCase):

    def setUp(self):
        self.participants = FakeParticipantManager()
        self.manager = VisitManager(self.participants)

        self.visits = self.manager.schedule_visits(
            "P001", [7, 14], "2027-01-01", 3
        )

        self.visit = self.visits[0]
        self.visit_id = self.visit["visit_id"]
        self.today = "2027-01-31"

    # Path 1: Visit does not exist
    def test_path_1_unknown_visit(self):
        with self.assertRaises(ValueError):
            self.manager.record_visit(
                "V999", "2027-01-08", self.today
            )

    # Path 2: Visit status is not Scheduled
    def test_path_2_invalid_status(self):
        self.visit["status"] = "Completed"

        with self.assertRaises(ValueError):
            self.manager.record_visit(
                self.visit_id, "2027-01-08", self.today
            )

    # Path 3: Visit is locked
    def test_path_3_locked_visit(self):
        self.visit["locked"] = True

        with self.assertRaises(ValueError):
            self.manager.record_visit(
                self.visit_id, "2027-01-08", self.today
            )

    # Path 4: Participant does not exist
    def test_path_4_missing_participant(self):
        self.participants.participant = None

        with self.assertRaises(ValueError):
            self.manager.record_visit(
                self.visit_id, "2027-01-08", self.today
            )

    # Path 5: Participant has withdrawn
    def test_path_5_withdrawn(self):
        self.participants.participant["status"] = "Withdrawn"

        with self.assertRaises(ValueError):
            self.manager.record_visit(
                self.visit_id, "2027-01-08", self.today
            )

    # Path 6: Date cannot be parsed
    def test_path_6_invalid_date(self):
        with self.assertRaises(ValueError):
            self.manager.record_visit(
                self.visit_id, "invalid", self.today
            )

    # Path 7: Date format is not canonical
    def test_path_7_invalid_format(self):
        with self.assertRaises(ValueError):
            self.manager.record_visit(
                self.visit_id, "20270108", self.today
            )

    # Path 8: Actual date > today
    def test_path_8_future_date(self):
        with self.assertRaises(ValueError):
            self.manager.record_visit(
                self.visit_id, "2027-02-01", self.today
            )

    # Path 9: Enrolment date is missing
    def test_path_9_missing_enrolment(self):
        del self.participants.participant["enrolment_date"]

        with self.assertRaises(ValueError):
            self.manager.record_visit(
                self.visit_id, "2027-01-08", self.today
            )

    # Path 10: Actual date < enrolment date
    def test_path_10_before_enrolment(self):
        with self.assertRaises(ValueError):
            self.manager.record_visit(
                self.visit_id, "2026-12-31", self.today
            )

    # Path 11: Previous visit is still scheduled
    def test_path_11_wrong_order(self):
        with self.assertRaises(ValueError):
            self.manager.record_visit(
                self.visits[1]["visit_id"],
                "2027-01-15",
                self.today
            )

    # Path 12: Actual date is within the window
    def test_path_12_valid_visit(self):
        result = self.manager.record_visit(
            self.visit_id, "2027-01-08", self.today
        )

        self.assertEqual(result["status"], "Completed")
        self.assertFalse(result["protocol_deviation"])

    # Path 13: Actual date is before the window
    def test_path_13_too_early(self):
        result = self.manager.record_visit(
            self.visit_id, "2027-01-04", self.today
        )

        self.assertEqual(result["status"], "Completed")
        self.assertTrue(result["protocol_deviation"])

    # Path 14: Actual date is after the window
    def test_path_14_too_late(self):
        result = self.manager.record_visit(
            self.visit_id, "2027-01-12", self.today
        )

        self.assertEqual(result["status"], "Completed")
        self.assertTrue(result["protocol_deviation"])


if __name__ == "__main__":
    unittest.main()
