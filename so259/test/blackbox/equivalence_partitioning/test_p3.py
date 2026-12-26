import unittest
from copy import deepcopy

from source.participant_manager import ParticipantManager
from source.study_manager import StudyManager


class ConsentPartitions(unittest.TestCase):
    # Vary one input class at a time from a valid consent.
    def setUp(self):
        self.studies = StudyManager()
        self.sid = self.studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 10)
        self.people = ParticipantManager(self.studies)
        self.today = "2026-12-26"
        self.pid = self.people.register_participant("Alex Reed", "2000-01-01", "M", [], self.today)
        self.person = self.people.find_participant(self.pid)
        self.args = dict(participant_id=self.pid, study_id=self.sid, version="1.0",
                         consent_date=self.today, witness_name="Jo", today=self.today)

    def reject(self, **changes):
        before = deepcopy(self.person)
        with self.assertRaises(ValueError):
            self.people.record_consent(**{**self.args, **changes})
        self.assertEqual(self.person, before)

    def test_valid_consent_and_repeat(self):
        self.people.record_consent(**self.args)
        self.people.record_consent(**self.args)
        self.assertEqual(self.person["consents"], [
            dict(study_id=self.sid, version="1.0", consent_date=self.today, witness_name="Jo")
        ])

    def test_withdrawn(self):
        self.person["status"] = "Withdrawn"
        self.reject()

    def test_different_study_version(self):
        self.studies.find_study(self.sid)["consent_version"] = "2.0"
        self.reject()

    def test_blank_version(self):
        self.reject(version=" ")

    def test_missing_study(self):
        self.reject(study_id="S999")

    def test_missing_participant(self):
        self.reject(participant_id="P999")

    def test_blank_witness(self):
        self.reject(witness_name=" ")

    def test_self_witness(self):
        self.reject(witness_name="  ALEX   reed ")

    def test_invalid_date(self):
        self.reject(consent_date="2026-11-31")

    def test_pre_p3_study(self):
        del self.studies.find_study(self.sid)["consent_version"]
        self.people.record_consent(**self.args)
        self.assertEqual(self.person["consents"][0]["version"], "1.0")
