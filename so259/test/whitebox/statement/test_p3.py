import unittest
from source.participant_manager import ParticipantManager
from source.study_manager import StudyManager


class ConsentStatements(unittest.TestCase):
    def setUp(self):
        studies = StudyManager()
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 20)
        studies.find_study(sid)["consent_version"] = "2.0"
        self.people = ParticipantManager(studies)
        today = "2026-12-26"
        pid = self.people.register_participant("Alex Reed", "2000-01-01", "F", [], today)
        self.person = self.people.find_participant(pid)
        self.args = dict(participant_id=pid, study_id=sid, version="2.0",
                         consent_date="2026-12-25", witness_name="Jo", today=today)
    #checks that the expected error is raised before any consent is saved
    def assert_rejected(self, message, **changes):
        args = self.args.copy()
        args.update(changes)
        with self.assertRaisesRegex(ValueError, message):
            self.people.record_consent(**args)
        self.assertNotIn("consents", self.person)
    #raise a missing participant error for P999
    def test_missing_participant(self):
        self.assert_rejected("Participant not found", participant_id="P999")
    #raise a missing study error for S999
    def test_missing_study(self):
        self.assert_rejected("Study not found", study_id="S999")
    #stop before saving consent for a withdrawn participant
    def test_withdrawn_participant(self):
        self.person["status"] = "Withdrawn"
        self.assert_rejected("Participant has withdrawn")
    #a space only reaches missing version error
    def test_blank_version(self):
        self.assert_rejected("Consent form version is required", version=" ")
    #version 1.0 reaches mismatch error because study uses version 2.0
    def test_wrong_version(self):
        self.assert_rejected("Consent form version does not match this study", version="1.0")
    #30th of feb reaches date reading error
    def test_impossible_date(self):
        self.assert_rejected("YYYY-MM-DD", consent_date="2026-02-30")
    #calculate 31 days since signing raises the expiry error
    def test_expired_consent(self):
        self.assert_rejected("within the last 30 days", consent_date="2026-11-25")
    #a space only name reaches missing witness error
    def test_blank_witness(self):
        self.assert_rejected("Witness name is required", witness_name=" ")
    #clean up both names and reject the participant as their own witness
    def test_self_witness(self):
        self.assert_rejected("Participant cannot witness their own consent",
                             witness_name=" ALEX  reed ")
    # the first call builds and saves the consent record
    def test_store_consent_once(self):
        expected = [{"study_id": self.args["study_id"], "version": "2.0",
                     "consent_date": "2026-12-25", "witness_name": "Jo"}]
        self.people.record_consent(**self.args)
        self.assertEqual(self.person["consents"], expected)
        self.people.record_consent(**self.args)
        self.assertEqual(self.person["consents"], expected)
