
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


class TestRandomScheduleVisits(unittest.TestCase):

    def setUp(self):
        self.random = random.Random(42)

    # Generate 100 valid random schedules
    def test_random_valid_schedules(self):

        for i in range(100):

            manager = VisitManager(FakeParticipantManager())

            number_of_visits = self.random.randint(1, 12)

            schedule_days = sorted(
                self.random.sample(
                    range(0, 365), number_of_visits
                )
            )

            window_days = self.random.randint(0, 14)

            start = date(2027, 1, 1) + timedelta(
                days=self.random.randint(0, 365)
            )

            with self.subTest(iteration=i):

                visits = manager.schedule_visits(
                    "P001",
                    schedule_days,
                    start.isoformat(),
                    window_days
                )

                self.assertEqual(len(visits), number_of_visits)

                for index, visit in enumerate(visits):

                    expected_date = start + timedelta(
                        days=schedule_days[index]
                    )

                    self.assertEqual(
                        visit["scheduled_date"],
                        expected_date.isoformat()
                    )

                    self.assertEqual(
                        visit["visit_number"], index + 1
                    )

                    self.assertEqual(
                        visit["window_start"],
                        (expected_date - timedelta(
                            days=window_days
                        )).isoformat()
                    )

                    self.assertEqual(
                        visit["window_end"],
                        (expected_date + timedelta(
                            days=window_days
                        )).isoformat()
                    )

    # Generate 100 invalid random visit windows
    def test_random_invalid_windows(self):

        for i in range(100):

            manager = VisitManager(FakeParticipantManager())

            window_days = self.random.choice([
                self.random.randint(-100, -1),
                self.random.randint(15, 100)
            ])

            with self.subTest(iteration=i):

                with self.assertRaises(ValueError):

                    manager.schedule_visits(
                        "P001", [0, 7],
                        "2027-01-01", window_days
                    )

                self.assertEqual(len(manager.visits), 0)

    # Generate 100 invalid negative visit days
    def test_random_negative_days(self):

        for i in range(100):

            manager = VisitManager(FakeParticipantManager())

            negative_day = self.random.randint(-365, -1)

            with self.subTest(iteration=i):

                with self.assertRaises(ValueError):

                    manager.schedule_visits(
                        "P001",
                        [negative_day, 7],
                        "2027-01-01", 3
                    )

                self.assertEqual(len(manager.visits), 0)


if __name__ == "__main__":
    unittest.main()
