
import unittest

from source.visit_manager import VisitManager


class FakeParticipantManager:

    def find_participant(self, participant_id):
        if participant_id == "P001":
            return {
                "participant_id": participant_id,
                "status": "Enrolled"
            }

        if participant_id == "P002":
            return {
                "participant_id": participant_id,
                "status": "Registered"
            }

        return None


class TestV1SymbolicExecution(unittest.TestCase):

    def setUp(self):
        self.manager = VisitManager(
            FakeParticipantManager()
        )

    # Path 1: Participant does not exist
    def test_path_1_unknown_participant(self):
        with self.assertRaisesRegex(
            ValueError, "Participant does not exist"
        ):
            self.manager.schedule_visits(
                "P999", [0, 7], "2027-01-01", 3
            )

    # Path 2: Participant exists but is not enrolled
    def test_path_2_not_enrolled(self):
        with self.assertRaisesRegex(
            ValueError, "Participant must be enrolled"
        ):
            self.manager.schedule_visits(
                "P002", [0, 7], "2027-01-01", 3
            )

    # Path 3: Participant already has a schedule
    def test_path_3_existing_schedule(self):
        self.manager.schedule_visits(
            "P001", [0, 7], "2027-01-01", 3
        )

        with self.assertRaisesRegex(
            ValueError, "Participant already has a schedule"
        ):
            self.manager.schedule_visits(
                "P001", [0, 14], "2027-01-01", 3
            )

    # Path 4: Number of visits is below 1
    def test_path_4_empty_schedule(self):
        with self.assertRaisesRegex(
            ValueError, "Schedule must contain 1 to 12 visits"
        ):
            self.manager.schedule_visits(
                "P001", [], "2027-01-01", 3
            )

    # Path 5: Number of visits is above 12
    def test_path_5_too_many_visits(self):
        with self.assertRaisesRegex(
            ValueError, "Schedule must contain 1 to 12 visits"
        ):
            self.manager.schedule_visits(
                "P001", list(range(13)), "2027-01-01", 3
            )

    # Path 6: A visit day is negative
    def test_path_6_negative_day(self):
        with self.assertRaisesRegex(
            ValueError, "Visit days cannot be negative"
        ):
            self.manager.schedule_visits(
                "P001", [-1, 7], "2027-01-01", 3
            )

    # Path 7: Visit days are not increasing
    def test_path_7_unordered_days(self):
        with self.assertRaisesRegex(
            ValueError, "Visit days must be in increasing order"
        ):
            self.manager.schedule_visits(
                "P001", [7, 0], "2027-01-01", 3
            )

    # Path 8: Window is below zero
    def test_path_8_negative_window(self):
        with self.assertRaisesRegex(
            ValueError, "Window days must be between 0 and 14"
        ):
            self.manager.schedule_visits(
                "P001", [0, 7], "2027-01-01", -1
            )

    # Path 9: Window is above fourteen
    def test_path_9_excessive_window(self):
        with self.assertRaisesRegex(
            ValueError, "Window days must be between 0 and 14"
        ):
            self.manager.schedule_visits(
                "P001", [0, 7], "2027-01-01", 15
            )

    # Path 10: All selected constraints are satisfied
    def test_path_10_successful_schedule(self):
        visits = self.manager.schedule_visits(
            "P001", [0, 7, 28], "2027-01-01", 3
        )

        self.assertEqual(len(visits), 3)
        self.assertEqual(visits[0]["status"], "Scheduled")
        self.assertEqual(visits[0]["visit_number"], 1)
        self.assertEqual(visits[2]["visit_number"], 3)


if __name__ == "__main__":
    unittest.main()
