import unittest

from source.participant_manager import ParticipantManager
from source.study_manager import StudyManager


class ConsentDateBoundaries(unittest.TestCase):
    def setUp(self):
        studies = StudyManager()
        self.sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 10)
        self.people = ParticipantManager(studies)
        self.today = "2026-12-26"
        self.pid = self.people.register_participant("Alex", "2000-01-01", "F", [], self.today)
        self.person = self.people.find_participant(self.pid)

    def record(self, signed):
        self.people.record_consent(self.pid, self.sid, "1.0", signed, "Jo", self.today)
    #test checks consent is signed today and that it is accepted
    def test_today(self):
        self.record("2026-12-26")
        self.assertEqual(self.person["consents"][0]["consent_date"], self.today)
    #test checks that a signature that is dated a day in the future is not accepted
    def test_tomorrow(self):
        with self.assertRaises(ValueError):
            self.record("2026-12-27")
        self.assertNotIn("consents", self.person)
    #test checks that a signature data 30days ago is still accepted
    def test_thirty_days_ago(self):
        self.record("2026-11-26")
        self.assertEqual(self.person["consents"][0]["consent_date"], "2026-11-26")
    #test checks that a signature signed 31 days ago is not accepted and is too old
    def test_thirty_one_days_ago(self):
        with self.assertRaises(ValueError):
            self.record("2026-11-25")
        self.assertNotIn("consents", self.person)
