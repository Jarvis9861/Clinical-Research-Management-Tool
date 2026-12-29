
import unittest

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


class TestRecordVitals(unittest.TestCase):

    def setUp(self):
        self.participants = FakeParticipantManager()
        self.manager = VisitManager(self.participants)

        self.visit = self.manager.schedule_visits(
            "P001", [7], "2027-01-01", 3
        )[0]

        self.visit_id = self.visit["visit_id"]

        self.manager.record_visit(
            self.visit_id, "2027-01-08", "2027-01-31"
        )

    # Valid vital signs
    def test_valid_vitals(self):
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

    # Accept decimal values
    def test_decimal_values(self):
        result = self.manager.record_vitals(
            self.visit_id, 120.5, 80.5, 75.5, 36.8, 70.5
        )

        self.assertEqual(result["temperature"], 36.8)
        self.assertEqual(result["weight"], 70.5)

    # Accept minimum boundary values
    def test_minimum_values(self):
        result = self.manager.record_vitals(
            self.visit_id, 50, 30, 30, 34, 20
        )

        self.assertEqual(result["systolic"], 50)
        self.assertEqual(result["diastolic"], 30)
        self.assertEqual(result["heart_rate"], 30)
        self.assertEqual(result["temperature"], 34)
        self.assertEqual(result["weight"], 20)

    # Accept maximum boundary values
    def test_maximum_values(self):
        result = self.manager.record_vitals(
            self.visit_id, 250, 150, 220, 42, 300
        )

        self.assertEqual(result["systolic"], 250)
        self.assertEqual(result["diastolic"], 150)
        self.assertEqual(result["heart_rate"], 220)
        self.assertEqual(result["temperature"], 42)
        self.assertEqual(result["weight"], 300)

    # Reject unknown visit
    def test_unknown_visit(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                "V999", 120, 80, 75, 37, 70
            )

    # Reject scheduled visit
    def test_scheduled_visit(self):
        self.visit["status"] = "Scheduled"

        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 75, 37, 70
            )

    # Reject missed visit
    def test_missed_visit(self):
        self.visit["status"] = "Missed"

        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 75, 37, 70
            )

    # Reject locked visit
    def test_locked_visit(self):
        self.visit["locked"] = True

        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 75, 37, 70
            )

    # Systolic below minimum
    def test_systolic_below_minimum(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 49, 30, 75, 37, 70
            )

    # Systolic above maximum
    def test_systolic_above_maximum(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 251, 80, 75, 37, 70
            )

    # Diastolic below minimum
    def test_diastolic_below_minimum(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 29, 75, 37, 70
            )

    # Diastolic above maximum
    def test_diastolic_above_maximum(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 200, 151, 75, 37, 70
            )

    # Heart rate below minimum
    def test_heart_rate_below_minimum(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 29, 37, 70
            )

    # Heart rate above maximum
    def test_heart_rate_above_maximum(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 221, 37, 70
            )

    # Temperature below minimum
    def test_temperature_below_minimum(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 75, 33.9, 70
            )

    # Temperature above maximum
    def test_temperature_above_maximum(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 75, 42.1, 70
            )

    # Weight below minimum
    def test_weight_below_minimum(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 75, 37, 19
            )

    # Weight above maximum
    def test_weight_above_maximum(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 75, 37, 301
            )

    # Reject equal blood pressure values
    def test_equal_blood_pressure(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 100, 100, 75, 37, 70
            )

    # Reject systolic lower than diastolic
    def test_reversed_blood_pressure(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 80, 100, 75, 37, 70
            )

    # Reject text values
    def test_string_value(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, "120", 80, 75, 37, 70
            )

    # Reject missing values
    def test_none_value(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, None, 37, 70
            )

    # Reject boolean values
    def test_boolean_value(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 75, True, 70
            )

    # Reject NaN
    def test_nan_value(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 75,
                float("nan"), 70
            )

    # Reject infinity
    def test_infinite_value(self):
        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 75, 37,
                float("inf")
            )

    # Invalid values must not save anything
    def test_invalid_values_not_saved(self):
        original = self.visit.copy()

        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 120, 80, 75, 37, 301
            )

        self.assertEqual(self.visit, original)
        self.assertIsNone(self.visit["vitals"])

    # Invalid values must not overwrite existing vitals
    def test_existing_vitals_unchanged(self):
        self.manager.record_vitals(
            self.visit_id, 120, 80, 75, 37, 70
        )

        original = self.visit["vitals"].copy()

        with self.assertRaises(ValueError):
            self.manager.record_vitals(
                self.visit_id, 130, 85, 80, 37, 301
            )

        self.assertEqual(self.visit["vitals"], original)

    # Allow valid updates to an unlocked visit
    def test_update_vitals(self):
        self.manager.record_vitals(
            self.visit_id, 120, 80, 75, 37, 70
        )

        result = self.manager.record_vitals(
            self.visit_id, 130, 85, 80, 37.5, 72
        )

        self.assertEqual(result["systolic"], 130)
        self.assertEqual(result["weight"], 72)

    # Reset outdated triage results
    def test_reset_triage(self):
        self.visit["triage"] = "Previous result"

        self.manager.record_vitals(
            self.visit_id, 120, 80, 75, 37, 70
        )

        self.assertIsNone(self.visit["triage"])


if __name__ == "__main__":
    unittest.main()
