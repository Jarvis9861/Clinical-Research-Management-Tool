
import unittest
from datetime import date, timedelta

from source.visit_manager import VisitManager


class FakeParticipantManager:

    def find_participant(self, participant_id):
        return {
            "participant_id": participant_id,
            "status": "Enrolled"
        }


class TestV2Concolic(unittest.TestCase):

    def setUp(self):
        self.manager = VisitManager(
            FakeParticipantManager()
        )

        self.visit = self.manager.schedule_visits(
            "P001", [7], "2027-01-01", 3
        )[0]

        self.visit_id = self.visit["visit_id"]

    def test_concolic_date_paths(self):

        # Initial concrete input
        scheduled = date(2027, 1, 8)

        result = self.manager.check_visit_window(
            self.visit_id, scheduled.isoformat()
        )

        self.assertEqual(result, "On time")

        # Negate selected date constraints
        mutations = [
            (-1, "Early"),
            (1, "Late"),
            (-3, "Early"),
            (3, "Late"),
            (-4, "Too early"),
            (4, "Too late")
        ]

        for offset, expected in mutations:

            actual = scheduled + timedelta(days=offset)

            with self.subTest(offset=offset):

                result = self.manager.check_visit_window(
                    self.visit_id, actual.isoformat()
                )

                self.assertEqual(result, expected)

    def test_concolic_status_paths(self):

        # Initial valid status
        self.assertEqual(
            self.manager.check_visit_window(
                self.visit_id, "2027-01-08"
            ),
            "On time"
        )

        # Negate the scheduled status constraint
        for status in ["Completed", "Missed"]:

            self.visit["status"] = status

            with self.subTest(status=status):

                with self.assertRaisesRegex(
                    ValueError, "Only scheduled visits"
                ):
                    self.manager.check_visit_window(
                        self.visit_id, "2027-01-08"
                    )

    def test_concolic_validation_paths(self):

        # Initial valid input
        self.assertEqual(
            self.manager.check_visit_window(
                self.visit_id, "2027-01-08"
            ),
            "On time"
        )

        # Explore alternative validation paths
        mutations = [
            ("V999", "2027-01-08",
             "Visit does not exist"),

            (self.visit_id, "2027-02-30",
             "Invalid actual date"),

            (self.visit_id, "20270108",
             "Use YYYY-MM-DD")
        ]

        for visit_id, actual_date, expected in mutations:

            with self.subTest(actual_date=actual_date):

                with self.assertRaisesRegex(
                    ValueError, expected
                ):
                    self.manager.check_visit_window(
                        visit_id, actual_date
                    )


if __name__ == "__main__":
    unittest.main()
