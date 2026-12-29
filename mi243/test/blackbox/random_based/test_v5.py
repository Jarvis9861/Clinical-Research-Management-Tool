
import unittest
import random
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


class TestRandomTriageVitals(unittest.TestCase):

    def setUp(self):
        self.rng = random.Random(42)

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

    def check_level(self, expected, systolic,
                    diastolic, heart_rate,
                    temperature, weight):

        self.manager.record_vitals(
            self.visit_id,
            systolic,
            diastolic,
            heart_rate,
            temperature,
            weight
        )

        result = self.manager.triage_vitals(
            self.visit_id
        )

        self.assertEqual(result, expected)
        self.assertEqual(self.visit["triage"], expected)

    # Generate random normal vital signs
    def test_random_normal_vitals(self):

        for i in range(100):

            with self.subTest(iteration=i):

                self.check_level(
                    "Normal",
                    self.rng.randint(91, 139),
                    self.rng.randint(60, 89),
                    self.rng.randint(50, 100),
                    self.rng.uniform(36, 37.9),
                    self.rng.uniform(20, 300)
                )

    # Generate random moderate vital signs
    def test_random_moderate_vitals(self):

        for i in range(100):

            with self.subTest(iteration=i):

                self.check_level(
                    "Moderate",
                    self.rng.randint(81, 90),
                    self.rng.randint(50, 70),
                    self.rng.randint(30, 49),
                    self.rng.uniform(36, 37.9),
                    self.rng.uniform(20, 300)
                )

    # Generate random high alert vital signs
    def test_random_high_vitals(self):

        for i in range(100):

            with self.subTest(iteration=i):

                self.check_level(
                    "High",
                    self.rng.randint(140, 179),
                    self.rng.randint(90, 119),
                    self.rng.randint(101, 139),
                    self.rng.uniform(38, 39.4),
                    self.rng.uniform(20, 300)
                )

    # Generate random critical vital signs
    def test_random_critical_vitals(self):

        for i in range(100):

            with self.subTest(iteration=i):

                self.check_level(
                    "Critical",
                    self.rng.randint(180, 250),
                    self.rng.randint(120, 150),
                    self.rng.randint(140, 220),
                    self.rng.uniform(39.5, 42),
                    self.rng.uniform(20, 300)
                )

    # Generate random conflicting alert conditions
    def test_random_alert_priority(self):

        for i in range(100):

            with self.subTest(iteration=i):

                self.check_level(
                    "Critical",
                    self.rng.randint(140, 179),
                    self.rng.randint(90, 119),
                    self.rng.randint(30, 49),
                    self.rng.uniform(39.5, 42),
                    self.rng.uniform(20, 300)
                )

    # Randomly remove one required vital sign
    def test_random_missing_vitals(self):

        fields = [
            "systolic",
            "diastolic",
            "heart_rate",
            "temperature",
            "weight"
        ]

        for i in range(100):

            self.manager.record_vitals(
                self.visit_id,
                120, 80, 75, 37, 70
            )

            field = self.rng.choice(fields)

            del self.visit["vitals"][field]

            original = deepcopy(self.visit)

            with self.subTest(iteration=i, field=field):

                with self.assertRaises(ValueError):

                    self.manager.triage_vitals(
                        self.visit_id
                    )

                self.assertEqual(self.visit, original)


if __name__ == "__main__":
    unittest.main()
