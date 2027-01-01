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
    # every rejected case must rasie a error and leave a participants record un changed
    def reject(self, **changes):
        before = deepcopy(self.person)
        with self.assertRaises(ValueError):
            self.people.record_consent(**{**self.args, **changes})
        self.assertEqual(self.person, before)
    #submiiting the same valid consent 2 times store only 1 record
    def test_valid_consent_and_repeat(self):
        self.people.record_consent(**self.args)
        self.people.record_consent(**self.args)
        self.assertEqual(self.person["consents"], [
            dict(study_id=self.sid, version="1.0", consent_date=self.today, witness_name="Jo")
        ])
    #consent from a withdrawn participant is not accepted
    def test_withdrawn(self):
        self.person["status"] = "Withdrawn"
        self.reject()
    #the form 1.0 is not accepted is the study uses version 2.0
    def test_different_study_version(self):
        self.studies.find_study(self.sid)["consent_version"] = "2.0"
        self.reject()
    #a blank form is rejected
    def test_blank_version(self):
        self.reject(version=" ")
    #consent for a study that is not known is rejected
    def test_missing_study(self):
        self.reject(study_id="S999")
    #consent for a unknown participant is rejected
    def test_missing_participant(self):
        self.reject(participant_id="P999")
    #a witness name that is blank is rejected
    def test_blank_witness(self):
        self.reject(witness_name=" ")
    #a participant cannot be their own witness and is rejected
    def test_self_witness(self):
        self.reject(witness_name="  ALEX   reed ")
    # a date that does not exist is rejected
    def test_invalid_date(self):
        self.reject(consent_date="2026-11-31")
    #a study that is older with no version field accepted the version 1.0
    def test_pre_p3_study(self):
        del self.studies.find_study(self.sid)["consent_version"]
        self.people.record_consent(**self.args)
        self.assertEqual(self.person["consents"][0]["version"], "1.0")
