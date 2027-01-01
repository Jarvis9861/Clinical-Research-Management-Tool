import unittest
from source.participant_manager import ParticipantManager
from source.study_manager import StudyManager


class EligibilityStatements(unittest.TestCase):
    def setUp(self):
        studies = StudyManager()
        self.sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 20)
        studies.set_eligibility_criteria(self.sid, 18, 65, "F", ["Condition A"])
        self.study = studies.find_study(self.sid)
        self.study["status"] = "Recruiting"
        self.people = ParticipantManager(studies)
        self.today = "2026-12-26"
        self.pid = self.people.register_participant(
            "Alex Reed", "2008-12-26", "F", ["Condition B"], self.today
        )
        self.person = self.people.find_participant(self.pid)

    def screen(self):
        return self.people.check_eligibility(self.pid, self.sid, self.today)
    #an unknown id reaches missing participant return statement
    def test_missing_participant(self):
        self.pid = "P999"
        self.assertEqual(self.screen(), "Participant not found")
    #an unknown study id reaches the missing study return
    def test_missing_study(self):
        self.sid = "S999"
        self.assertEqual(self.screen(), "Study not found")
    #screening stops when the study is still in planning stage
    def test_study_in_planning(self):
        self.study["status"] = "Planning"
        self.assertEqual(self.screen(), "Study is not recruiting")
    #remove the criteria and it reaches the missing rules return
    def test_missing_criteria(self):
        del self.study["criteria"]
        self.assertEqual(self.screen(), "Eligibility criteria have not been set")
    #return the withdrawal message for a participant that has withdrawn
    def test_withdrawn_participant(self):
        self.person["status"] = "Withdrawn"
        self.assertEqual(self.screen(), "Participant has withdrawn")
    #return the enrolment message for someone who has already been enrolled
    def test_enrolled_participant(self):
        self.person["status"] = "Enrolled"
        self.assertEqual(self.screen(), "Participant is already enrolled")
    #30th of feb returns the date reading error
    def test_impossible_date(self):
        self.today = "2026-02-30"
        self.assertEqual(self.screen(), "screening date must be a valid date in format (YYYY-MM-DD)")
    #the date is read but is rejected due to format
    def test_compact_date(self):
        self.today = "20261226"
        self.assertEqual(self.screen(), "screening date must be a valid date in format (YYYY-MM-DD)")
    #return date error when screening is before birth
    def test_screening_before_birth(self):
        self.today = "2008-12-25"
        self.assertEqual(self.screen(), "screening date preceeds birth date")
    #adjust the age to 17 and return the age rejection
    def test_day_before_eighteenth_birthday(self):
        self.today = "2026-12-25"
        self.assertEqual(self.screen(), "Age outside the eligible range")
    #return the sex mismatch for the F only study
    def test_sex_mismatch(self):
        self.person["sex"] = "M"
        self.assertEqual(self.screen(), "Sex does not match study criteria")
    #skip condition B and then return the matching exclusion
    def test_excluded_condition(self):
        self.person["conditions"].append("condition a")
        self.assertEqual(self.screen(), "Excluded condition: condition a")
    # passing every check reaches the final eligible return
    def test_eligible(self):
        self.assertEqual(self.screen(), "Eligible")
