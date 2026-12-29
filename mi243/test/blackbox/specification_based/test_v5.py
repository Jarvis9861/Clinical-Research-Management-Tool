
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


class TestTriageVitals(unittest.TestCase):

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

    # Helper method to record and triage vitals
    def check_level(self, expected, systolic=120,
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

    # Normal alert tests

    def test_normal_vitals(self):
        self.check_level("Normal")

    def test_normal_boundary_systolic(self):
        self.check_level("Normal", systolic=91)

    def test_normal_boundary_heart_rate_low(self):
        self.check_level("Normal", heart_rate=50)

    def test_normal_boundary_heart_rate_high(self):
        self.check_level("Normal", heart_rate=100)

    def test_normal_boundary_temperature(self):
        self.check_level("Normal", temperature=37.9)

    def test_normal_boundary_blood_pressure(self):
        self.check_level(
            "Normal", systolic=139, diastolic=89
        )

    # Moderate alert tests

    def test_moderate_low_heart_rate(self):
        self.check_level("Moderate", heart_rate=49)

    def test_moderate_low_systolic(self):
        self.check_level(
            "Moderate", systolic=90, diastolic=60
        )

    def test_moderate_above_critical_systolic(self):
        self.check_level(
            "Moderate", systolic=81, diastolic=60
        )

    # High alert tests

    def test_high_systolic(self):
        self.check_level("High", systolic=140)

    def test_high_diastolic(self):
        self.check_level("High", diastolic=90)

    def test_high_temperature(self):
        self.check_level("High", temperature=38)

    def test_high_heart_rate(self):
        self.check_level("High", heart_rate=101)

    def test_high_below_critical_systolic(self):
        self.check_level("High", systolic=179)

    def test_high_below_critical_diastolic(self):
        self.check_level(
            "High", systolic=150, diastolic=119
        )

    def test_high_below_critical_temperature(self):
        self.check_level("High", temperature=39.4)

    def test_high_below_critical_heart_rate(self):
        self.check_level("High", heart_rate=139)

    # Critical alert tests

    def test_critical_high_systolic(self):
        self.check_level("Critical", systolic=180)

    def test_critical_high_diastolic(self):
        self.check_level(
            "Critical", systolic=150, diastolic=120
        )

    def test_critical_low_systolic(self):
        self.check_level(
            "Critical", systolic=80, diastolic=60
        )

    def test_critical_temperature(self):
        self.check_level("Critical", temperature=39.5)

    def test_critical_heart_rate(self):
        self.check_level("Critical", heart_rate=140)

    # Alert priority tests

    def test_critical_over_high(self):
        self.check_level(
            "Critical",
            systolic=150,
            temperature=39.5
        )

    def test_critical_over_moderate(self):
        self.check_level(
            "Critical",
            heart_rate=45,
            temperature=39.5
        )

    def test_high_over_moderate(self):
        self.check_level(
            "High",
            heart_rate=45,
            temperature=38
        )

    # Validation tests

    def test_unknown_visit(self):
        with self.assertRaises(ValueError):
            self.manager.triage_vitals("V999")

    def test_no_vitals_recorded(self):
        with self.assertRaises(ValueError):
            self.manager.triage_vitals(self.visit_id)

    def test_missing_vital_fields(self):

        fields = [
            "systolic",
            "diastolic",
            "heart_rate",
            "temperature",
            "weight"
        ]

        for field in fields:

            self.manager.record_vitals(
                self.visit_id, 120, 80, 75, 37, 70
            )

            del self.visit["vitals"][field]

            with self.subTest(field=field):
                with self.assertRaises(ValueError):
                    self.manager.triage_vitals(
                        self.visit_id
                    )

    def test_none_vital_values(self):

        fields = [
            "systolic",
            "diastolic",
            "heart_rate",
            "temperature",
            "weight"
        ]

        for field in fields:

            self.manager.record_vitals(
                self.visit_id, 120, 80, 75, 37, 70
            )

            self.visit["vitals"][field] = None

            with self.subTest(field=field):
                with self.assertRaises(ValueError):
                    self.manager.triage_vitals(
                        self.visit_id
                    )

    # Weight must be present but does not affect triage

    def test_minimum_weight(self):
        self.check_level("Normal", weight=20)

    def test_maximum_weight(self):
        self.check_level("Normal", weight=300)

    # Check that the alert level can be recalculated

    def test_recalculate_triage(self):
        self.check_level("Critical", temperature=40)
        self.check_level("Normal", temperature=37)

    # Check that invalid triage leaves records unchanged

    def test_invalid_triage_unchanged_record(self):

        self.manager.record_vitals(
            self.visit_id, 120, 80, 75, 37, 70
        )

        del self.visit["vitals"]["weight"]

        original = deepcopy(self.visit)

        with self.assertRaises(ValueError):
            self.manager.triage_vitals(self.visit_id)

        self.assertEqual(self.visit, original)


if __name__ == "__main__":
    unittest.main()
