
import unittest
import random
from copy import deepcopy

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


class TestRandomRecordVitals(unittest.TestCase):

    def setUp(self):
        self.random = random.Random(42)
        self.participants = FakeParticipantManager()
        self.manager = VisitManager(self.participants)

        self.visit = self.manager.schedule_visits(
            "P001", [7], "2027-01-01", 3
        )[0]

        self.visit_id = self.visit["visit_id"]

        self.manager.record_visit(
            self.visit_id, "2027-01-08", "2027-01-31"
        )

    # Generate random valid vital signs
    def test_random_valid_vitals(self):

        for i in range(100):

            systolic = self.random.randint(50, 250)
            diastolic = self.random.randint(
                30, min(150, systolic - 1)
            )

            heart_rate = self.random.randint(30, 220)
            temperature = round(
                self.random.uniform(34, 42), 2
            )
            weight = round(
                self.random.uniform(20, 300), 2
            )

            with self.subTest(iteration=i):

                result = self.manager.record_vitals(
                    self.visit_id,
                    systolic,
                    diastolic,
                    heart_rate,
                    temperature,
                    weight
                )

                self.assertEqual(result, {
                    "systolic": systolic,
                    "diastolic": diastolic,
                    "heart_rate": heart_rate,
                    "temperature": temperature,
                    "weight": weight
                })

                self.assertEqual(
                    self.visit["vitals"], result
                )

    # Generate random values below permitted ranges
    def test_random_below_minimum(self):

        minimums = [50, 30, 30, 34, 20]

        for i in range(100):

            values = [120, 80, 75, 37, 70]
            index = self.random.randint(0, 4)

            values[index] = (
                minimums[index]
                - self.random.uniform(0.1, 100)
            )

            original = deepcopy(self.visit)

            with self.subTest(iteration=i):

                with self.assertRaises(ValueError):
                    self.manager.record_vitals(
                        self.visit_id, *values
                    )

                self.assertEqual(self.visit, original)

    # Generate random values above permitted ranges
    def test_random_above_maximum(self):

        maximums = [250, 150, 220, 42, 300]

        for i in range(100):

            values = [120, 80, 75, 37, 70]
            index = self.random.randint(0, 4)

            values[index] = (
                maximums[index]
                + self.random.uniform(0.1, 100)
            )

            original = deepcopy(self.visit)

            with self.subTest(iteration=i):

                with self.assertRaises(ValueError):
                    self.manager.record_vitals(
                        self.visit_id, *values
                    )

                self.assertEqual(self.visit, original)

    # Generate invalid blood pressure combinations
    def test_random_invalid_blood_pressure(self):

        for i in range(100):

            systolic = self.random.randint(50, 150)
            diastolic = self.random.randint(
                systolic, 150
            )

            original = deepcopy(self.visit)

            with self.subTest(iteration=i):

                with self.assertRaises(ValueError):
                    self.manager.record_vitals(
                        self.visit_id,
                        systolic,
                        diastolic,
                        75, 37, 70
                    )

                self.assertEqual(self.visit, original)

    # Generate random invalid data types
    def test_random_invalid_types(self):

        invalid_values = [
            None, True, False, "120",
            [], {}, "invalid"
        ]

        for i in range(100):

            values = [120, 80, 75, 37, 70]
            index = self.random.randint(0, 4)

            values[index] = self.random.choice(
                invalid_values
            )

            original = deepcopy(self.visit)

            with self.subTest(iteration=i):

                with self.assertRaises(ValueError):
                    self.manager.record_vitals(
                        self.visit_id, *values
                    )

                self.assertEqual(self.visit, original)

    # Generate random invalid visit conditions
    def test_random_invalid_visit_conditions(self):

        for i in range(100):

            status, locked = self.random.choice([
                ("Scheduled", False),
                ("Missed", False),
                ("Completed", True)
            ])

            self.visit["status"] = status
            self.visit["locked"] = locked

            original = deepcopy(self.visit)

            with self.subTest(iteration=i):

                with self.assertRaises(ValueError):
                    self.manager.record_vitals(
                        self.visit_id,
                        120, 80, 75, 37, 70
                    )

                self.assertEqual(self.visit, original)


if __name__ == "__main__":
    unittest.main()
