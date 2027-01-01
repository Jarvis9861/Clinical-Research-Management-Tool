import unittest
from copy import deepcopy
from source.participant_manager import ParticipantManager
from source.study_manager import StudyManager


class ReconsentStatements(unittest.TestCase):
    def setUp(self):
        studies = StudyManager()
        self.sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 20)
        self.study = studies.find_study(self.sid)
        self.study.update(consent_version="2.0", consent_updated_on="2026-12-01",
                          retired_consent_versions=["1.0"])
        self.people = ParticipantManager(studies)
        self.pid = self.people.register_participant("Alex Reed", "1995-01-01", "F", [], "2026-11-20")
        self.person = self.people.find_participant(self.pid)
        self.person.update(status="Enrolled", study_id=self.sid, consents=[{
            "study_id": self.sid, "version": "1.0", "consent_date": "2026-11-20",
            "witness_name": "Jo",
        }])
        self.args = dict(participant_id=self.pid, new_version="2.0",
                         consent_date="2026-12-15", today="2026-12-26")
    #check the error and make sure the earlier signatures and preserved
    def reject(self, message, **changes):
        history = deepcopy(self.person["consents"])
        args = self.args.copy()
        args.update(changes)
        with self.assertRaisesRegex(ValueError, message):
            self.people.reconsent_participant(**args)
        self.assertEqual(self.person["consents"], history)
    #the participant lookup raises an error for P999
    def test_missing_participant(self):
        self.reject("Participant not found", participant_id="P999")
    #the status check rejects re consent for a registered participant
    def test_registered_participant(self):
        self.person["status"] = "Registered"
        self.reject("Only enrolled participants can re-consent")
    #an unknown study id reaches the enrolled study error
    def test_missing_study(self):
        self.person["study_id"] = "S999"
        self.reject("Enrolled study not found")
    #asking to sign version 1.0 raises current version error
    def test_wrong_version(self):
        self.reject("Use the current study form version", new_version="1.0")
    #removing the form update date reaches the missing update error
    def test_missing_update(self):
        del self.study["consent_updated_on"]
        self.reject("No form update recorded")
    #sign once so the next call can reach the already signed error
    def test_current_version_already_signed(self):
        self.people.reconsent_participant(**self.args)
        self.reject("Participant already signed the current version")
    #filter out the other study's signature then reject the reconsent
    def test_old_signature_from_another_study(self):
        self.person["consents"][0]["study_id"] = "S999"
        self.reject("No consent to an earlier form for this study")
    # 32nd of december reaches the impossible date error
    def test_impossible_date(self):
        self.reject("Invalid re-consent date", consent_date="2026-12-32")
    #the seperate format check rejects a date written without any dashes
    def test_compact_date(self):
        self.reject("Dates must use YYYY-MM-DD", consent_date="20261215")
    #try signing before the update and after today to reach the range error
    def test_signing_outside_permitted_dates(self):
        for day in ("2026-11-30", "2026-12-27"):
            with self.subTest(day=day):
                self.reject("Signing must be between the form update and today", consent_date=day)

    def check_recorded(self, day, expected):
        history = deepcopy(self.person["consents"])
        self.args["consent_date"] = day
        result = self.people.reconsent_participant(**self.args)
        self.assertEqual(result, expected)
        self.assertEqual(self.person["consents"], history + [{
            "study_id": self.sid, "version": "2.0", "consent_date": day, "timeliness": expected,
        }])
    #calculate "on time" on day 14, save the signing and return that label
    def test_day_fourteen(self):
        self.check_recorded("2026-12-15", "On time")
    # calculate "late" on day 15 and add the signing after the old one
    def test_day_fifteen(self):
        self.check_recorded("2026-12-16", "Late")
