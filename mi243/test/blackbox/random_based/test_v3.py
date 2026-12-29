
import unittest
import random
from datetime import date, timedelta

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


class TestRandomRecordVisit(unittest.TestCase):

    def setUp(self):
        self.random = random.Random(42)
        self.scheduled = date(2027, 3, 1)
        self.today = date(2027, 6, 1)

    def create_visit(self, window):
        participants = FakeParticipantManager()
        manager = VisitManager(participants)

        visit = manager.schedule_visits(
            "P001", [0],
            self.scheduled.isoformat(), window
        )[0]

        return manager, participants, visit

    # Generate 100 visits within the allowed window
    def test_random_within_window(self):

        for i in range(100):

            window = self.random.randint(0, 14)
            manager, participants, visit = self.create_visit(window)

            offset = self.random.randint(-window, window)
            actual = self.scheduled + timedelta(days=offset)

            with self.subTest(iteration=i):

                result = manager.record_visit(
                    visit["visit_id"],
                    actual.isoformat(),
                    self.today.isoformat()
                )

                self.assertEqual(result["status"], "Completed")
                self.assertEqual(result["actual_date"], actual.isoformat())
                self.assertFalse(result["protocol_deviation"])

    # Generate 100 visits outside the allowed window
    def test_random_protocol_deviations(self):

        for i in range(100):

            window = self.random.randint(0, 14)
            manager, participants, visit = self.create_visit(window)

            offset = window + self.random.randint(1, 30)
            direction = self.random.choice([-1, 1])

            actual = self.scheduled + timedelta(
                days=offset * direction
            )

            with self.subTest(iteration=i):

                result = manager.record_visit(
                    visit["visit_id"],
                    actual.isoformat(),
                    self.today.isoformat()
                )

                self.assertEqual(result["status"], "Completed")
                self.assertTrue(result["protocol_deviation"])

    # Generate 100 future visit dates
    def test_random_future_dates(self):

        for i in range(100):

            manager, participants, visit = self.create_visit(3)

            actual = self.today + timedelta(
                days=self.random.randint(1, 365)
            )

            original = visit.copy()

            with self.subTest(iteration=i):

                with self.assertRaises(ValueError):
                    manager.record_visit(
                        visit["visit_id"],
                        actual.isoformat(),
                        self.today.isoformat()
                    )

                self.assertEqual(visit, original)

    # Generate 100 dates before enrolment
    def test_random_before_enrolment(self):

        for i in range(100):

            manager, participants, visit = self.create_visit(3)

            actual = date(2027, 1, 1) - timedelta(
                days=self.random.randint(1, 365)
            )

            original = visit.copy()

            with self.subTest(iteration=i):

                with self.assertRaises(ValueError):
                    manager.record_visit(
                        visit["visit_id"],
                        actual.isoformat(),
                        self.today.isoformat()
                    )

                self.assertEqual(visit, original)

    # Generate 100 invalid record conditions
    def test_random_invalid_conditions(self):

        for i in range(100):

            manager, participants, visit = self.create_visit(3)

            condition = self.random.choice([
                "Completed",
                "Missed",
                "Locked",
                "Withdrawn"
            ])

            if condition == "Locked":
                visit["locked"] = True

            elif condition == "Withdrawn":
                participants.participant["status"] = "Withdrawn"

            else:
                visit["status"] = condition

            original = visit.copy()

            with self.subTest(iteration=i):

                with self.assertRaises(ValueError):
                    manager.record_visit(
                        visit["visit_id"],
                        self.scheduled.isoformat(),
                        self.today.isoformat()
                    )

                self.assertEqual(visit, original)


if __name__ == "__main__":
    unittest.main()
