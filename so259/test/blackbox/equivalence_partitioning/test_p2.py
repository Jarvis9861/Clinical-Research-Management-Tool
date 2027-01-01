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
    # a participant who meets every rule is eligible. screening should also leave both the participant and study un altered
    def test_matching_records(self):
        before = deepcopy((self.person, self.study))
        self.assertEqual(self.screen(), "Eligible")
        self.assertEqual((self.person, self.study), before)
    #a unknown participant id gives a Participant not found error
    def test_participant_missing(self):
        self.pid = "P999"
        self.assertEqual(self.screen(), "Participant not found")
    # a unknown study id gives a Study not found error
    def test_study_missing(self):
        self.sid = "S999"
        self.assertEqual(self.screen(), "Study not found")
    #a study thats still in planning cannot screen recruits
    def test_study_in_planning(self):
        self.study ["status"] = "Planning"
        self.assertEqual(self.screen(), "Study is not recruiting")
    #screening identifies a participant who has withdrawn
    def test_withdrawn(self):
        self.person ["status"] = "Withdrawn"
        self.assertEqual(self.screen(), "Participant has withdrawn")
    #screening already identifies someone who is already enrolled
    def test_already_enrolled(self):
        self.person ["status"] = "Enrolled"
        self.assertEqual(self.screen(), "Participant is already enrolled")
    # a participant who is M does not meet a study thats requirement is F
    def test_sex_mismatch(self):
        self.person["sex"] ="M"
        self.assertEqual(self.screen(), "Sex does not match study criteria")
    #a excluded condition is recognised even in lower case
    def test_excluded_condition(self):
        self.person["conditions"].append("condition a")
        self.assertEqual(self.screen(), "Excluded condition: condition a")
    #screening reports when a study has no eligibilty rules
    def test_criteria_missing(self):
        del self.study["criteria"]
        self.assertEqual(self.screen(), "Eligibility criteria have not been set")
