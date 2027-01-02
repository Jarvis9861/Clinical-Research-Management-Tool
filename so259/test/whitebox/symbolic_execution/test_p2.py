import unittest
from source.participant_manager import ParticipantManager
from source.study_manager import StudyManager
# P2: Check eligibility - symbolic execution tests
# A = age at screening; C = participant conditions; X = excluded conditions.

# path 1: participant ID is unknown -> participant missing
# path 2: study ID is unknown -> study missing
# path 3: study is in Planning -> study is not recruiting
# path 4: study has no criteria -> report missing criteria
# path 5: participant is Withdrawn -> report withdrawal
# path 6: participant is Enrolled -> report existing enrolment
# path 7: screening date is 30 th February -> date error
# path 8: screening date has no dashes -> format error
# path 9: screening date is before birth -> date error
# path 10: birthday is tomorrow, A = 18 - 1 = 17 -> too young
# path 11: study requires F and participant is M -> sex mismatch
# path 12: second condition is in X -> return the excluded condition
# path 13: A = 18 and the only condition is outside X -> Eligible
class TestEligibility(unittest.TestCase):

    #path 1 - participant ID is unknown produces participant missing
    def test_path_1(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = "S999"
        pid = "P999"
        result = people.check_eligibility(pid, sid, "2026-12-26")
        self.assertEqual(result, 'Participant not found')

    #path 2 - study ID is unknown produces study missing
    def test_path_2(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = "S999"
        pid = people.register_participant("Alex Reed", "2008-12-26", "F", ["Condition B"], "2026-12-26")
        result = people.check_eligibility(pid, sid, "2026-12-26")
        self.assertEqual(result, 'Study not found')

    #path 3 - study is in Planning produces study is not recruiting
    def test_path_3(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "2008-12-26", "F", ["Condition B"], "2026-12-26")
        study = studies.find_study(sid)
        studies.set_eligibility_criteria(sid, 18, 65, "F", ["Condition A"])
        result = people.check_eligibility(pid, sid, "2026-12-26")
        self.assertEqual(result, 'Study is not recruiting')

    #path 4 - study has no criteria generates report missing criteria
    def test_path_4(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "2008-12-26", "F", ["Condition B"], "2026-12-26")
        study = studies.find_study(sid)
        study["status"] = "Recruiting"
        result = people.check_eligibility(pid, sid, "2026-12-26")
        self.assertEqual(result, 'Eligibility criteria have not been set')

    #path 5 - participant is Withdrawn produces report withdrawal
    def test_path_5(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "2008-12-26", "F", ["Condition B"], "2026-12-26")
        study = studies.find_study(sid)
        studies.set_eligibility_criteria(sid, 18, 65, "F", ["Condition A"])
        study["status"] = "Recruiting"
        person = people.find_participant(pid)
        person["status"] = "Withdrawn"
        result = people.check_eligibility(pid, sid, "2026-12-26")
        self.assertEqual(result, 'Participant has withdrawn')

    #path 6 - participant is Enrolled generates report existing enrolment
    def test_path_6(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "2008-12-26", "F", ["Condition B"], "2026-12-26")
        study = studies.find_study(sid)
        studies.set_eligibility_criteria(sid, 18, 65, "F", ["Condition A"])
        study["status"] = "Recruiting"
        person = people.find_participant(pid)
        person["status"] = "Enrolled"
        result = people.check_eligibility(pid, sid, "2026-12-26")
        self.assertEqual(result, 'Participant is already enrolled')

    #path 7 - screening date is 30 th feb so causes date error
    def test_path_7(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "2008-12-26", "F", ["Condition B"], "2026-12-26")
        study = studies.find_study(sid)
        studies.set_eligibility_criteria(sid, 18, 65, "F", ["Condition A"])
        study["status"] = "Recruiting"
        result = people.check_eligibility(pid, sid, "2026-02-30")
        self.assertEqual(result, 'screening date must be a valid date in format (YYYY-MM-DD)')

    #path 8 - screening date has no dashes produces format error
    def test_path_8(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "2008-12-26", "F", ["Condition B"], "2026-12-26")
        study = studies.find_study(sid)
        studies.set_eligibility_criteria(sid, 18, 65, "F", ["Condition A"])
        study["status"] = "Recruiting"
        result = people.check_eligibility(pid, sid, "20261226")
        self.assertEqual(result, 'screening date must be a valid date in format (YYYY-MM-DD)')

    #path 9 - screening date is before birth causes date error
    def test_path_9(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "2008-12-26", "F", ["Condition B"], "2026-12-26")
        study = studies.find_study(sid)
        studies.set_eligibility_criteria(sid, 18, 65, "F", ["Condition A"])
        study["status"] = "Recruiting"
        result = people.check_eligibility(pid, sid, "2008-12-25")
        self.assertEqual(result, 'screening date preceeds birth date')

    #path 10 - birthday is tomorrow, A = 18 - 1 = 17 means too young
    def test_path_10(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "2008-12-26", "F", ["Condition B"], "2026-12-26")
        study = studies.find_study(sid)
        studies.set_eligibility_criteria(sid, 18, 65, "F", ["Condition A"])
        study["status"] = "Recruiting"
        result = people.check_eligibility(pid, sid, "2026-12-25")
        self.assertEqual(result, 'Age outside the eligible range')

    #path 11 - study requires F and participant is M causes sex mismatch error
    def test_path_11(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "2008-12-26", "F", ["Condition B"], "2026-12-26")
        study = studies.find_study(sid)
        studies.set_eligibility_criteria(sid, 18, 65, "F", ["Condition A"])
        study["status"] = "Recruiting"
        person = people.find_participant(pid)
        person["sex"] = "M"
        result = people.check_eligibility(pid, sid, "2026-12-26")
        self.assertEqual(result, 'Sex does not match study criteria')

    #path 12 - second condition is in X -> return the excluded condition
    def test_path_12(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "2008-12-26", "F", ["Condition B"], "2026-12-26")
        study = studies.find_study(sid)
        studies.set_eligibility_criteria(sid, 18, 65, "F", ["Condition A"])
        study["status"] = "Recruiting"
        person = people.find_participant(pid)
        person["conditions"].append("condition a")
        result = people.check_eligibility(pid, sid, "2026-12-26")
        self.assertEqual(result, 'Excluded condition: condition a')

    #path 13 - A = 18 and the only condition is outside X means Eligible
    def test_path_13(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "2008-12-26", "F", ["Condition B"], "2026-12-26")
        study = studies.find_study(sid)
        studies.set_eligibility_criteria(sid, 18, 65, "F", ["Condition A"])
        study["status"] = "Recruiting"
        result = people.check_eligibility(pid, sid, "2026-12-26")
        self.assertEqual(result, 'Eligible')

if __name__ == "__main__":
    unittest.main()
