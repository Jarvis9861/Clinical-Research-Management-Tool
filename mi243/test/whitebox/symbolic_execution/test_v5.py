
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


class TestV5SymbolicExecution(unittest.TestCase):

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

    def check_path(self, expected, systolic=120,
                   diastolic=80, heart_rate=75,
                   temperature=37, weight=70):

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

    # Path 1: Visit does not exist
    def test_path_1_unknown_visit(self):
        with self.assertRaises(ValueError):
            self.manager.triage_vitals("V999")

    # Path 2: No vitals recorded
    def test_path_2_no_vitals(self):
        with self.assertRaises(ValueError):
            self.manager.triage_vitals(self.visit_id)

    # Path 3: Required vital is missing
    def test_path_3_missing_vital(self):

        self.manager.record_vitals(
            self.visit_id,
            120, 80, 75, 37, 70
        )

        del self.visit["vitals"]["weight"]

        original = deepcopy(self.visit)

        with self.assertRaises(ValueError):
            self.manager.triage_vitals(self.visit_id)

        self.assertEqual(self.visit, original)

    # Path 4: Systolic >= 180
    def test_path_4_critical_systolic_high(self):
        self.check_path("Critical", systolic=180)

    # Path 5: Diastolic >= 120
    def test_path_5_critical_diastolic(self):
        self.check_path(
            "Critical", systolic=150, diastolic=120
        )

    # Path 6: Systolic <= 80
    def test_path_6_critical_systolic_low(self):
        self.check_path(
            "Critical", systolic=80, diastolic=60
        )

    # Path 7: Temperature >= 39.5
    def test_path_7_critical_temperature(self):
        self.check_path(
            "Critical", temperature=39.5
        )

    # Path 8: Heart rate >= 140
    def test_path_8_critical_heart_rate(self):
        self.check_path(
            "Critical", heart_rate=140
        )

    # Path 9: Systolic >= 140 but below 180
    def test_path_9_high_systolic(self):
        self.check_path("High", systolic=140)

    # Path 10: Diastolic >= 90 but below 120
    def test_path_10_high_diastolic(self):
        self.check_path("High", diastolic=90)

    # Path 11: Temperature >= 38 but below 39.5
    def test_path_11_high_temperature(self):
        self.check_path("High", temperature=38)

    # Path 12: Heart rate > 100 but below 140
    def test_path_12_high_heart_rate(self):
        self.check_path("High", heart_rate=101)

    # Path 13: Heart rate < 50
    def test_path_13_moderate_heart_rate(self):
        self.check_path("Moderate", heart_rate=49)

    # Path 14: Systolic <= 90 but above 80
    def test_path_14_moderate_systolic(self):
        self.check_path(
            "Moderate", systolic=90, diastolic=60
        )

    # Path 15: No alert conditions satisfied
    def test_path_15_normal(self):
        self.check_path("Normal")

    # Path 16: Critical overrides lower alerts
    def test_path_16_critical_priority(self):
        self.check_path(
            "Critical",
            systolic=150,
            heart_rate=45,
            temperature=40
        )

    # Path 17: High overrides moderate
    def test_path_17_high_priority(self):
        self.check_path(
            "High",
            heart_rate=45,
            temperature=38
        )


if __name__ == "__main__":
    unittest.main()
