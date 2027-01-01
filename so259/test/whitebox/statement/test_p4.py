import unittest
from copy import deepcopy

from source.participant_manager import ParticipantManager
from source.study_manager import StudyManager


class EnrolmentStatements(unittest.TestCase):
    def setUp(self):
        studies = StudyManager()
        self.today = "2026-12-26"
        self.sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        studies.set_eligibility_criteria(self.sid, 18, 65, "Any", [])
        self.study = studies.find_study(self.sid)
        self.study.update({
            "status": "Recruiting",
            "sites": [{"name": "Central", "capacity": 3}],
            "consent_version": "1.0",
        })
        self.people = ParticipantManager(studies)
        self.pid = self.register_with_consent("Alex Reed")
        self.person = self.people.find_participant(self.pid)

    def register_with_consent(self, name):
        pid = self.people.register_participant(name, "1995-01-01", "F", [], self.today)
        self.people.record_consent(pid, self.sid, "1.0", self.today, "Jo", self.today)
        return pid
    #a rejected enrollment must leave the participant record as it was before
    def assert_rejected(self, message, site="Central"):
        before = deepcopy(self.person)
        with self.assertRaisesRegex(ValueError, message):
            self.people.enrol_participant(self.pid, self.sid, site, self.today)
        self.assertEqual(self.person, before)
    #a failed eligibility check raises the withdrawal message
    def test_eligibility_rejection(self):
        self.person["status"] = "Withdrawn"
        self.assert_rejected("Participant has withdrawn")
    #a registered person with a study id reaches the existing record error
    def test_existing_enrolment_record(self):
        self.person["study_id"] = "S999"
        self.assert_rejected("Participant already has an enrolment record")
    #a start date of tommorow raises study start error
    def test_study_has_not_started(self):
        self.study["start_date"] = "2026-12-27"
        self.assert_rejected("Study has not started")
    #switching the study to version 2.0 makes the previously saved 1.0 consent invalid
    def test_outdated_consent(self):
        self.study["consent_version"] = "2.0"
        self.assert_rejected("Current consent for this study is required")
    #finish searching the sites and raise an error because west is missing
    def test_unknown_site(self):
        self.assert_rejected("Site does not belong to this study", site="West")
    #fill the studys only place then reach study full error
    def test_study_target_reached(self):
        self.study["target_enrolment"] = 1
        other = self.register_with_consent("Sam Reed")
        self.people.enrol_participant(other, self.sid, "Central", self.today)
        self.assert_rejected("Study recruitment target has been reached")
    #fill central while the study still has space to reach the site full error
    def test_site_capacity_reached(self):
        self.study["sites"][0]["capacity"] = 1
        other = self.register_with_consent("Sam Reed")
        self.people.enrol_participant(other, self.sid, "Central", self.today)
        self.assert_rejected("Site has reached capacity")
    #update the enrolment records and save the site as central and return study id
    def test_successful_enrolment(self):
        expected = dict(self.person, status="Enrolled", study_id=self.sid,
                        site_name="Central", enrolment_date=self.today)
        result = self.people.enrol_participant(self.pid, self.sid, " central ", self.today)
        self.assertEqual(result, self.sid)
        self.assertEqual(self.person, expected)
