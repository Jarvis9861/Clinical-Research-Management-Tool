import unittest

from copy import deepcopy
from source.participant_manager import ParticipantManager
from source.study_manager import StudyManager

class EligibilityPartitionsTest(unittest.TestCase):
    def setUp(self):
        self.today = "2026-12-26"
        self.studies = StudyManager()
        self.sid = self.studies.create_study("test", 1, "2026-01-01", "2027-01-01", 20)
        self.studies.set_eligibility_criteria(self.sid, 18, 65, "F", ["Condition A"])
        self.study = self.studies.find_study(self.sid)
        self.study ["status"] = "Recruiting"
        self.people = ParticipantManager(self.studies)
        self.pid = self.people.register_participant("test", "1995-04-01", "F", ["Condition B"], self.today)
        self.person = self.people.find_participant(self.pid)

    def screen(self):
        return self.people.check_eligibility(self.pid, self.sid, self.today)

    def test_matching_records(self):
        before = deepcopy((self.person, self.study))
        self.assertEqual(self.screen(), "Eligible")
        self.assertEqual((self.person, self.study), before)

    def test_participant_missing(self):
        self.pid = "P999"
        self.assertEqual(self.screen(), "Participant not found")

    def test_study_missing(self):
        self.sid = "S999"
        self.assertEqual(self.screen(), "Study not found")

    def test_study_in_planning(self):
        self.study ["status"] = "Planning"
        self.assertEqual(self.screen(), "Study is not recruiting")

    def test_withdrawn(self):
        self.person ["status"] = "Withdrawn"
        self.assertEqual(self.screen(), "Participant has withdrawn")

    def test_already_enrolled(self):
        self.person ["status"] = "Enrolled"
        self.assertEqual(self.screen(), "Participant is already enrolled")

    def test_sex_mismatch(self):
        self.person["sex"] ="M"
        self.assertEqual(self.screen(), "Sex does not match study criteria")

    def test_excluded_condition(self):
        self.person["conditions"].append("condition a")
        self.assertEqual(self.screen(), "Excluded condition: condition a")

    def test_criteria_missing(self):
        del self.study["criteria"]
        self.assertEqual(self.screen(), "Eligibility criteria have not been set")
