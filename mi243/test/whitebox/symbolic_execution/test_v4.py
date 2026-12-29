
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


class TestV4SymbolicExecution(unittest.TestCase):

    def setUp(self):
        self.manager = VisitManager(
            FakeParticipantManager()
        )

        self.visit = self.manager.schedule_visits(
            "P001", [7], "2027-01-01", 3
        )[0]

        self.visit_id = self.visit["visit_id"]

        self.manager.record_visit(
            self.visit_id, "2027-01-08", "2027-01-31"
        )

    # Path 1: Visit does not exist
    def test_path_1_unknown_visit(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                "V999", 120, 80, 75, 37, 70
            )

    # Path 2: Visit status is not Completed
    def test_path_2_invalid_status(self):
        self.visit["status"] = "Scheduled"

        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 75, 37, 70
            )

    # Path 3: Visit is locked
    def test_path_3_locked_visit(self):
        self.visit["locked"] = True

        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 75, 37, 70
            )

    # Path 4: Input is not numeric
    def test_path_4_invalid_type(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, "75", 37, 70
            )

    # Path 5: Value is below minimum
    def test_path_5_below_minimum(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 49, 30, 75, 37, 70
            )

    # Path 6: Value is above maximum
    def test_path_6_above_maximum(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 251, 80, 75, 37, 70
            )

    # Path 7: Systolic equals diastolic
    def test_path_7_equal_pressure(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 100, 100, 75, 37, 70
            )

    # Path 8: Systolic is lower than diastolic
    def test_path_8_reversed_pressure(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 80, 100, 75, 37, 70
            )

    # Path 9: All values satisfy the constraints
    def test_path_9_valid_values(self):
        result = self.manager.record_vitals(
            self.visit_id, 120, 80, 75, 37, 70
        )

        self.assertEqual(result, {
            "systolic": 120,
            "diastolic": 80,
            "heart_rate": 75,
            "temperature": 37,
            "weight": 70
        })

    # Path 10: Minimum boundary constraints
    def test_path_10_minimum_values(self):
        result = self.manager.record_vitals(
            self.visit_id, 50, 30, 30, 34, 20
        )

        self.assertEqual(result["systolic"], 50)
        self.assertEqual(result["weight"], 20)

    # Path 11: Maximum boundary constraints
    def test_path_11_maximum_values(self):
        result = self.manager.record_vitals(
            self.visit_id, 250, 150, 220, 42, 300
        )

        self.assertEqual(result["systolic"], 250)
        self.assertEqual(result["weight"], 300)

    # Path 12: Failure leaves the record unchanged
    def test_path_12_unchanged_record(self):
        original = deepcopy(self.visit)

        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 75, 37, 301
            )

        self.assertEqual(self.visit, original)


if __name__ == "__main__":
    unittest.main()
