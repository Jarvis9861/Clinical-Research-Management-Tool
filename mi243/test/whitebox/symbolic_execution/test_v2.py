
import unittest

from source.visit_manager import VisitManager


class FakeParticipantManager:

    def find_participant(self, participant_id):
        return {
            "participant_id": participant_id,
            "status": "Enrolled"
        }


class TestV2SymbolicExecution(unittest.TestCase):

    def setUp(self):
        self.manager = VisitManager(
            FakeParticipantManager()
        )

        self.visit = self.manager.schedule_visits(
            "P001", [7], "2027-01-01", 3
        )[0]

        self.visit_id = self.visit["visit_id"]

    # Path 1: Visit does not exist
    def test_path_1_unknown_visit(self):
        with self.assertRaisesRegex(
            ValueError, "Visit does not exist"
        ):
            self.manager.check_visit_window(
                "V999", "2027-01-08"
            )

    # Path 2: Visit is not scheduled
    def test_path_2_invalid_status(self):
        self.visit["status"] = "Completed"

        with self.assertRaisesRegex(
            ValueError, "Only scheduled visits"
        ):
            self.manager.check_visit_window(
                self.visit_id, "2027-01-08"
            )

    # Path 3: Invalid actual date
    def test_path_3_invalid_date(self):
        with self.assertRaisesRegex(
            ValueError, "Invalid actual date"
        ):
            self.manager.check_visit_window(
                self.visit_id, "2027-02-30"
            )

    # Path 4: Non-standard date format
    def test_path_4_invalid_format(self):
        with self.assertRaisesRegex(
            ValueError, "Use YYYY-MM-DD"
        ):
            self.manager.check_visit_window(
                self.visit_id, "20270108"
            )

    # Path 5: Actual date before window start
    def test_path_5_too_early(self):
        self.assertEqual(
            self.manager.check_visit_window(
                self.visit_id, "2027-01-04"
            ),
            "Too early"
        )

    # Path 6: Actual date after window end
    def test_path_6_too_late(self):
        self.assertEqual(
            self.manager.check_visit_window(
                self.visit_id, "2027-01-12"
            ),
            "Too late"
        )

    # Path 7: Early but within the window
    def test_path_7_early(self):
        self.assertEqual(
            self.manager.check_visit_window(
                self.visit_id, "2027-01-06"
            ),
            "Early"
        )

    # Path 8: Late but within the window
    def test_path_8_late(self):
        self.assertEqual(
            self.manager.check_visit_window(
                self.visit_id, "2027-01-10"
            ),
            "Late"
        )

    # Path 9: Actual date equals scheduled date
    def test_path_9_on_time(self):
        self.assertEqual(
            self.manager.check_visit_window(
                self.visit_id, "2027-01-08"
            ),
            "On time"
        )


if __name__ == "__main__":
    unittest.main()
