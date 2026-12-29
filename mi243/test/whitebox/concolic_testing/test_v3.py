
import unittest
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


class TestV3Concolic(unittest.TestCase):

    def create_manager(self):

        participants = FakeParticipantManager()
        manager = VisitManager(participants)

        visits = manager.schedule_visits(
            "P001", [7, 14], "2027-01-01", 3
        )

        return manager, participants, visits

    # Explore alternative date constraints
    def test_concolic_date_paths(self):

        seed = date(2027, 1, 8)

        # Offset, expected deviation
        cases = [
            (0, False),
            (-1, False),
            (1, False),
            (-3, False),
            (3, False),
            (-4, True),
            (4, True)
        ]

        for offset, expected in cases:

            manager, participants, visits = self.create_manager()

            actual = seed + timedelta(days=offset)

            with self.subTest(offset=offset):

                result = manager.record_visit(
                    visits[0]["visit_id"],
                    actual.isoformat(),
                    "2027-01-31"
                )

                self.assertEqual(
                    result["status"], "Completed"
                )

                self.assertEqual(
                    result["protocol_deviation"], expected
                )

    # Negate record validation conditions
    def test_concolic_record_paths(self):

        conditions = [
            "Completed",
            "Missed",
            "Locked",
            "Withdrawn",
            "Missing participant",
            "Missing enrolment"
        ]

        for condition in conditions:

            manager, participants, visits = self.create_manager()

            visit = visits[0]

            if condition == "Locked":
                visit["locked"] = True

            elif condition == "Withdrawn":
                participants.participant["status"] = "Withdrawn"

            elif condition == "Missing participant":
                participants.participant = None

            elif condition == "Missing enrolment":
                del participants.participant["enrolment_date"]

            else:
                visit["status"] = condition

            original = visit.copy()

            with self.subTest(condition=condition):

                with self.assertRaises(ValueError):
                    manager.record_visit(
                        visit["visit_id"],
                        "2027-01-08",
                        "2027-01-31"
                    )

                self.assertEqual(visit, original)

    # Explore invalid date constraints
    def test_concolic_invalid_dates(self):

        cases = [
            ("2026-12-31", "2027-01-31"),
            ("2027-02-01", "2027-01-31"),
            ("2027-02-30", "2027-01-31"),
            ("20270108", "2027-01-31"),
            ("2027-01-08", "20270131")
        ]

        for actual, today in cases:

            manager, participants, visits = self.create_manager()

            with self.subTest(actual=actual, today=today):

                with self.assertRaises(ValueError):
                    manager.record_visit(
                        visits[0]["visit_id"],
                        actual,
                        today
                    )

    # Explore alternative previous visit statuses
    def test_concolic_visit_order(self):

        statuses = [
            "Scheduled",
            "Completed",
            "Missed"
        ]

        for status in statuses:

            manager, participants, visits = self.create_manager()

            visits[0]["status"] = status

            with self.subTest(previous_status=status):

                if status == "Scheduled":

                    with self.assertRaises(ValueError):
                        manager.record_visit(
                            visits[1]["visit_id"],
                            "2027-01-15",
                            "2027-01-31"
                        )

                else:

                    result = manager.record_visit(
                        visits[1]["visit_id"],
                        "2027-01-15",
                        "2027-01-31"
                    )

                    self.assertEqual(
                        result["status"], "Completed"
                    )


if __name__ == "__main__":
    unittest.main()
