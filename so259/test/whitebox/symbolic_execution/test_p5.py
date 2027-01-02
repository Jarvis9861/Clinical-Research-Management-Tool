import unittest
from source.participant_manager import ParticipantManager
from source.study_manager import StudyManager
# P5: Allocate treatment arm - symbolic execution tests
# For arm i, score = (total allocated + 1) * ratio_i - count_i * sum(ratios).
# 0 or 2 arms; up to three participant records. A tie keeps the 1'st arm.

# path 1: participant ID is unknown -> error
# path 2: participant is Registered -> enrolment required
# path 3: participant already has an arm -> reject the second allocation
# path 4: participant's study ID is unknown -> study error
# path 5: study has zero treatment arms -> arm error
# path 6: equal ratios and zero allocations give scores (1,1) -> choose first arm
# path 7: ratios (2,1) give scores (2,1), (1,2), (3,0) -> Treatment, Control, Treatment
class TestAllocation(unittest.TestCase):

    #path 1 - participant ID is unknown causing error
    def test_path_1(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = "S999"
        pid = "P999"
        with self.assertRaises(ValueError):
            people.randomise_participant(pid)

    #path 2 - participant is Registered meaning enrolment is required
    def test_path_2(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        with self.assertRaises(ValueError):
            people.randomise_participant(pid)

    #path 3 - participant already has an arm so reject the second allocation
    def test_path_3(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id=sid)
        person["arm_name"] = "Control"
        with self.assertRaises(ValueError):
            people.randomise_participant(pid)
        self.assertEqual(person["arm_name"], "Control")

    #path 4 - participant's study ID is unknown causing study error
    def test_path_4(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = "S999"
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id=sid)
        with self.assertRaises(ValueError):
            people.randomise_participant(pid)

    #path 5 - study has zero treatment arms causing arm error
    def test_path_5(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id=sid)
        with self.assertRaises(ValueError):
            people.randomise_participant(pid)

    #path 6 - equal ratios and zero allocations give scores (1,1) so choose first arm
    def test_path_6(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id=sid)
        studies.add_study_arm(sid, "Control", 1)
        studies.add_study_arm(sid, "Treatment", 1)
        self.assertEqual(people.randomise_participant(pid), "Control")
        self.assertEqual(person["arm_name"], "Control")

    #path 7 - ratios (2,1) give scores (2,1), (1,2), (3,0) -> Treatment, Control, Treatment
    def test_path_7(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id=sid)
        studies.add_study_arm(sid, "Treatment", 2)
        studies.add_study_arm(sid, "Control", 1)
        self.assertEqual(people.randomise_participant(pid), "Treatment")
        pid = people.register_participant("Sam", "1995-01-01", "F", [], "2026-12-26")
        people.find_participant(pid).update(status="Enrolled", study_id=sid)
        self.assertEqual(people.randomise_participant(pid), "Control")
        self.assertEqual(people.find_participant(pid)["arm_name"], "Control")
        pid = people.register_participant("Jo", "1995-01-01", "F", [], "2026-12-26")
        people.find_participant(pid).update(status="Enrolled", study_id=sid)
        self.assertEqual(people.randomise_participant(pid), "Treatment")
        self.assertEqual(people.find_participant(pid)["arm_name"], "Treatment")

if __name__ == "__main__":
    unittest.main()
