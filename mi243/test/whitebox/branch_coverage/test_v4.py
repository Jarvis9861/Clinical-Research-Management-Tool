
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


class TestV4BranchCoverage(unittest.TestCase):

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

    # Branch 1: Visit does not exist
    def test_unknown_visit(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                "V999", 120, 80, 75, 37, 70
            )

    # Branch 2: Visit is not completed
    def test_not_completed(self):
        self.visit["status"] = "Scheduled"

        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 75, 37, 70
            )

    # Branch 3: Visit is locked
    def test_locked_visit(self):
        self.visit["locked"] = True

        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 75, 37, 70
            )

    # Branch 4: Value is not numeric
    def test_invalid_type(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, "120", 80, 75, 37, 70
            )

    # Branch 5: Value is below its range
    def test_below_range(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 75, 33, 70
            )

    # Branch 6: Value is above its range
    def test_above_range(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 75, 37, 301
            )

    # Branch 7: Systolic is not higher than diastolic
    def test_invalid_blood_pressure(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 80, 100, 75, 37, 70
            )

    # Branch 8: All validations pass
    def test_successful_recording(self):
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

        self.assertEqual(self.visit["vitals"], result)
        self.assertIsNone(self.visit["triage"])

    # Verify failed validation does not change the record
    def test_failed_validation_unchanged(self):
        original = deepcopy(self.visit)

        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 75, 37, 301
            )

        self.assertEqual(self.visit, original)


if __name__ == "__main__":
    unittest.main()
