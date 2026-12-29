
import unittest
from copy import deepcopy

from source.visit_manager import VisitManager


class FakeParticipantManager:

    def find_participant(self, participant_id):
        if participant_id == "P001":
            return {
                "participant_id": "P001",
                "status": "Enrolled",
                "enrolment_date": "2027-01-01"
            }
        return None


class TestV5Concolic(unittest.TestCase):

    def setUp(self):
        self.manager = VisitManager(
            FakeParticipantManager()
        )

        self.visit = self.manager.schedule_visits(
            "P001", [7], "2027-01-01", 3
        )[0]

        self.visit_id = self.visit["visit_id"]

        self.manager.record_visit(
            self.visit_id,
            "2027-01-08",
            "2027-01-31"
        )

        # Initial concrete input
        self.seed = [120, 80, 75, 37, 70]

    def check_level(self, values, expected):

        self.manager.record_vitals(
            self.visit_id, *values
        )

        result = self.manager.triage_vitals(
            self.visit_id
        )

        self.assertEqual(result, expected)
        self.assertEqual(
            self.visit["triage"], expected
        )

    # Execute the initial concrete input
    def test_concolic_normal_seed(self):
        self.check_level(self.seed, "Normal")

    # Change individual inputs to reach critical paths
    def test_concolic_critical_constraints(self):

        cases = [
            (0, 180),
            (0, 80),
            (2, 140),
            (3, 39.5)
        ]

        for index, value in cases:

            values = self.seed.copy()
            values[index] = value

            if value == 80 and index == 0:
                values[1] = 60

            with self.subTest(index=index, value=value):
                self.check_level(values, "Critical")

        # Critical diastolic pressure
        self.check_level(
            [150, 120, 75, 37, 70],
            "Critical"
        )

    # Change inputs to reach high alert paths
    def test_concolic_high_constraints(self):

        cases = [
            (0, 140),
            (1, 90),
            (2, 101),
            (3, 38)
        ]

        for index, value in cases:

            values = self.seed.copy()
            values[index] = value

            with self.subTest(index=index, value=value):
                self.check_level(values, "High")

    # Change inputs to reach moderate alert paths
    def test_concolic_moderate_constraints(self):

        cases = [
            (0, 90),
            (2, 49)
        ]

        for index, value in cases:

            values = self.seed.copy()
            values[index] = value

            with self.subTest(index=index, value=value):
                self.check_level(values, "Moderate")

    # Explore both sides of alert boundaries
    def test_concolic_boundary_constraints(self):

        cases = [
            ([179, 80, 75, 37, 70], "High"),
            ([180, 80, 75, 37, 70], "Critical"),
            ([81, 60, 75, 37, 70], "Moderate"),
            ([80, 60, 75, 37, 70], "Critical"),
            ([139, 80, 75, 37, 70], "Normal"),
            ([140, 80, 75, 37, 70], "High"),
            ([91, 80, 75, 37, 70], "Normal"),
            ([90, 80, 75, 37, 70], "Moderate"),
            ([120, 80, 139, 37, 70], "High"),
            ([120, 80, 140, 37, 70], "Critical"),
            ([120, 80, 100, 37, 70], "Normal"),
            ([120, 80, 101, 37, 70], "High"),
            ([120, 80, 50, 37, 70], "Normal"),
            ([120, 80, 49, 37, 70], "Moderate"),
            ([120, 80, 75, 39.4, 70], "High"),
            ([120, 80, 75, 39.5, 70], "Critical"),
            ([120, 80, 75, 37.9, 70], "Normal"),
            ([120, 80, 75, 38, 70], "High"),
            ([150, 119, 75, 37, 70], "High"),
            ([150, 120, 75, 37, 70], "Critical"),
            ([120, 89, 75, 37, 70], "Normal"),
            ([120, 90, 75, 37, 70], "High")
        ]

        for values, expected in cases:

            with self.subTest(values=values):
                self.check_level(values, expected)

    # Explore overlapping alert conditions
    def test_concolic_alert_priority(self):

        cases = [
            ([150, 95, 45, 40, 70], "Critical"),
            ([120, 80, 45, 38, 70], "High"),
            ([85, 60, 150, 37, 70], "Critical")
        ]

        for values, expected in cases:

            with self.subTest(values=values):
                self.check_level(values, expected)

    # Negate the condition that all vitals are present
    def test_concolic_missing_vitals(self):

        fields = [
            "systolic",
            "diastolic",
            "heart_rate",
            "temperature",
            "weight"
        ]

        for field in fields:

            self.manager.record_vitals(
                self.visit_id, *self.seed
            )

            del self.visit["vitals"][field]

            original = deepcopy(self.visit)

            with self.subTest(field=field):

                with self.assertRaises(ValueError):
                    self.manager.triage_vitals(
                        self.visit_id
                    )

                self.assertEqual(
                    self.visit, original
                )


if __name__ == "__main__":
    unittest.main()
