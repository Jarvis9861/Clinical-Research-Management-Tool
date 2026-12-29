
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


class TestV5BranchCoverage(unittest.TestCase):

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

    # Unknown visit branch
    def test_unknown_visit(self):
        with self.assertRaises(ValueError):
            self.manager.triage_vitals("V999")

    # No recorded vitals branch
    def test_no_vitals(self):
        with self.assertRaises(ValueError):
            self.manager.triage_vitals(self.visit_id)

    # Missing required fields branch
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
                self.visit_id,
                120, 80, 75, 37, 70
            )

            del self.visit["vitals"][field]

            original = deepcopy(self.visit)

            with self.subTest(field=field):

                with self.assertRaises(ValueError):
                    self.manager.triage_vitals(
                        self.visit_id
                    )

                self.assertEqual(self.visit, original)

    # Critical branches
    def test_critical_systolic_high(self):
        self.check_level("Critical", systolic=180)

    def test_critical_diastolic_high(self):
        self.check_level(
            "Critical", systolic=150, diastolic=120
        )

    def test_critical_systolic_low(self):
        self.check_level(
            "Critical", systolic=80, diastolic=60
        )

    def test_critical_temperature(self):
        self.check_level("Critical", temperature=39.5)

    def test_critical_heart_rate(self):
        self.check_level("Critical", heart_rate=140)

    # High branches
    def test_high_systolic(self):
        self.check_level("High", systolic=140)

    def test_high_diastolic(self):
        self.check_level("High", diastolic=90)

    def test_high_temperature(self):
        self.check_level("High", temperature=38)

    def test_high_heart_rate(self):
        self.check_level("High", heart_rate=101)

    # Moderate branches
    def test_moderate_heart_rate(self):
        self.check_level("Moderate", heart_rate=49)

    def test_moderate_systolic(self):
        self.check_level(
            "Moderate", systolic=90, diastolic=60
        )

    # Normal branch
    def test_normal_vitals(self):
        self.check_level("Normal")

    # Check critical takes priority
    def test_critical_priority(self):
        self.check_level(
            "Critical",
            systolic=150,
            heart_rate=45,
            temperature=40
        )

    # Check high takes priority over moderate
    def test_high_priority(self):
        self.check_level(
            "High",
            heart_rate=45,
            temperature=38
        )


if __name__ == "__main__":
    unittest.main()
