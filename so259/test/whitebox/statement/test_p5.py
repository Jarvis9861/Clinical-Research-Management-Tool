import unittest
from source.participant_manager import ParticipantManager
from source.study_manager import StudyManager


class AllocationStatements(unittest.TestCase):
    def setUp(self):
        self.studies = StudyManager()
        self.sid = self.studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 10)
        self.people = ParticipantManager(self.studies)
        self.pid = self.add_enrolled("Alex Reed")
        self.person = self.people.find_participant(self.pid)

    def add_enrolled(self, name):
        pid = self.people.register_participant(name, "1995-01-01", "F", [], "2026-12-26")
        self.people.find_participant(pid).update(status="Enrolled", study_id=self.sid)
        return pid
    #raise an error when the participant lookup finds noone
    def test_missing_participant(self):
        with self.assertRaisesRegex(ValueError, "Participant not found"):
            self.people.randomise_participant("P999")
    #the status check rejects a person who is only just become registered
    def test_registered_participant(self):
        self.person["status"] = "Registered"
        with self.assertRaisesRegex(ValueError, "Participant must be enrolled"):
            self.people.randomise_participant(self.pid)
    #raise the repeat allocation error and keep existing arm
    def test_existing_allocation(self):
        self.person["arm_name"] = "Control"
        with self.assertRaisesRegex(ValueError, "Participant already has an arm allocation"):
            self.people.randomise_participant(self.pid)
        self.assertEqual(self.person["arm_name"], "Control")
    #an enrolled participant with an unknown study id reaches the study error
    def test_missing_study(self):
        self.person["study_id"] = "S999"
        with self.assertRaisesRegex(ValueError, "Participant's study not found"):
            self.people.randomise_participant(self.pid)
    #a study with no arms reaches the no treatment arms error
    def test_no_arms(self):
        with self.assertRaisesRegex(ValueError, "Study has no treatment arms"):
            self.people.randomise_participant(self.pid)
    #when the scores tie, save and return the first arm(Control)
    def test_equal_scores_choose_first_arm(self):
        self.studies.add_study_arm(self.sid, "Control", 1)
        self.studies.add_study_arm(self.sid, "Treatment", 1)
        self.assertEqual(self.people.randomise_participant(self.pid), "Control")
        self.assertEqual(self.person["arm_name"], "Control")
    #count the previous allocation and update the choice when another arm score higher
    def test_two_to_one_allocation(self):
        self.studies.add_study_arm(self.sid, "Treatment", 2)
        self.studies.add_study_arm(self.sid, "Control", 1)
        second = self.add_enrolled("Sam Reed")
        third = self.add_enrolled("Jo Reed")
        for pid, expected in [(self.pid, "Treatment"), (second, "Control"), (third, "Treatment")]:
            with self.subTest(participant=pid):
                self.assertEqual(self.people.randomise_participant(pid), expected)
                self.assertEqual(self.people.find_participant(pid)["arm_name"], expected)
