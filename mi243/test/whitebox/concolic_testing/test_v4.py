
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


class TestV4Concolic(unittest.TestCase):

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

        # Initial valid concrete input
        self.seed = [120, 80, 75, 37, 70]

    # Execute the initial valid path
    def test_concolic_valid_seed(self):
        result = self.manager.record_vitals(
            self.visit_id, *self.seed
        )

        self.assertEqual(result["systolic"], 120)
        self.assertEqual(result["diastolic"], 80)
        self.assertEqual(result["heart_rate"], 75)
        self.assertEqual(result["temperature"], 37)
        self.assertEqual(result["weight"], 70)

    # Negate individual range constraints
    def test_concolic_range_constraints(self):

        ranges = [
            (0, 50, 250),
            (1, 30, 150),
            (2, 30, 220),
            (3, 34, 42),
            (4, 20, 300)
        ]

        for index, minimum, maximum in ranges:

            for invalid_value in [
                minimum - 1, maximum + 1
            ]:

                values = self.seed.copy()
                values[index] = invalid_value

                original = deepcopy(self.visit)

                with self.subTest(
                    index=index,
                    value=invalid_value
                ):
                    with self.assertRaises(ValueError):
                        self.manager.record_vitals(
                            self.visit_id, *values
                        )

                    self.assertEqual(
                        self.visit, original
                    )

    # Negate the numeric input constraint
    def test_concolic_type_constraints(self):

        for index in range(5):

            values = self.seed.copy()
            values[index] = "invalid"

            original = deepcopy(self.visit)

            with self.subTest(index=index):

                with self.assertRaises(ValueError):
                    self.manager.record_vitals(
                        self.visit_id, *values
                    )

                self.assertEqual(self.visit, original)

    # Negate the blood pressure relationship
    def test_concolic_pressure_constraint(self):

        for systolic, diastolic in [
            (100, 100),
            (80, 100)
        ]:

            values = self.seed.copy()
            values[0] = systolic
            values[1] = diastolic

            original = deepcopy(self.visit)

            with self.subTest(
                systolic=systolic,
                diastolic=diastolic
            ):
                with self.assertRaises(ValueError):
                    self.manager.record_vitals(
                        self.visit_id, *values
                    )

                self.assertEqual(self.visit, original)

    # Negate visit status and locking constraints
    def test_concolic_visit_constraints(self):

        conditions = [
            ("Scheduled", False),
            ("Missed", False),
            ("Completed", True)
        ]

        for status, locked in conditions:

            self.visit["status"] = status
            self.visit["locked"] = locked

            original = deepcopy(self.visit)

            with self.subTest(
                status=status, locked=locked
            ):
                with self.assertRaises(ValueError):
                    self.manager.record_vitals(
                        self.visit_id, *self.seed
                    )

                self.assertEqual(self.visit, original)


if __name__ == "__main__":
    unittest.main()
