
import unittest
import random
from datetime import date, timedelta

from source.visit_manager import VisitManager


class FakeParticipantManager:

    def find_participant(self, participant_id):
        return {
            "participant_id": participant_id,
            "status": "Enrolled"
        }


class TestRandomVisitWindow(unittest.TestCase):

    def setUp(self):
        self.random = random.Random(42)

    # Generate 100 random dates inside the visit window
    def test_random_dates_inside_window(self):

        for i in range(100):

            manager = VisitManager(FakeParticipantManager())

            window = self.random.randint(0, 14)

            scheduled = date(2027, 1, 1) + timedelta(
                days=self.random.randint(0, 365)
            )

            visit = manager.schedule_visits(
                "P001", [0], scheduled.isoformat(), window
            )[0]

            offset = self.random.randint(-window, window)

            actual = scheduled + timedelta(days=offset)

            if offset < 0:
                expected = "Early"
            elif offset > 0:
                expected = "Late"
            else:
                expected = "On time"

            with self.subTest(iteration=i):

                result = manager.check_visit_window(
                    visit["visit_id"], actual.isoformat()
                )

                self.assertEqual(result, expected)

    # Generate 100 dates before the allowed window
    def test_random_dates_too_early(self):

        for i in range(100):

            manager = VisitManager(FakeParticipantManager())

            window = self.random.randint(0, 14)

            scheduled = date(2027, 1, 8)

            visit = manager.schedule_visits(
                "P001", [0], scheduled.isoformat(), window
            )[0]

            offset = window + self.random.randint(1, 100)

            actual = scheduled - timedelta(days=offset)

            with self.subTest(iteration=i):

                result = manager.check_visit_window(
                    visit["visit_id"], actual.isoformat()
                )

                self.assertEqual(result, "Too early")

    # Generate 100 dates after the allowed window
    def test_random_dates_too_late(self):

        for i in range(100):

            manager = VisitManager(FakeParticipantManager())

            window = self.random.randint(0, 14)

            scheduled = date(2027, 1, 8)

            visit = manager.schedule_visits(
                "P001", [0], scheduled.isoformat(), window
            )[0]

            offset = window + self.random.randint(1, 100)

            actual = scheduled + timedelta(days=offset)

            with self.subTest(iteration=i):

                result = manager.check_visit_window(
                    visit["visit_id"], actual.isoformat()
                )

                self.assertEqual(result, "Too late")

    # Generate 100 completed or missed visits
    def test_random_invalid_statuses(self):

        for i in range(100):

            manager = VisitManager(FakeParticipantManager())

            visit = manager.schedule_visits(
                "P001", [0], "2027-01-08", 3
            )[0]

            visit["status"] = self.random.choice(
                ["Completed", "Missed"]
            )

            with self.subTest(iteration=i):

                with self.assertRaises(ValueError):

                    manager.check_visit_window(
                        visit["visit_id"], "2027-01-08"
                    )


if __name__ == "__main__":
    unittest.main()
