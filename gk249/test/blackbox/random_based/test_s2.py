import random
import unittest

from source.study_manager import StudyManager, STUDY_STATUSES


# S2: change study status - random inputs, checked against the acceptance
# criteria
class TestChangeStudyStatus(unittest.TestCase):

    # random based: 50 random new statuses picked from a fully set up study
    def test_random_new_status(self):
        random.seed(5)
        choices = STUDY_STATUSES + ["Finished", "Paused"]
        for i in range(50):
            new_status = random.choice(choices)
            sm = StudyManager()
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            100)
            sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
            sm.add_study_arm("S001", "Drug A", 1)
            sm.add_site("S001", "Leicester Royal", 50)
            if new_status == "Recruiting":
                sm.change_study_status("S001", new_status, 0)
                self.assertEqual("Recruiting", sm.studies[0]["status"])
            else:
                with self.assertRaises(Exception):
                    sm.change_study_status("S001", new_status, 0)
                self.assertEqual("Planning", sm.studies[0]["status"])

    # random based: 50 random enrolled counts from -5 to 20
    def test_random_enrolled_count(self):
        random.seed(6)
        for i in range(50):
            enrolled = random.randint(-5, 20)
            sm = StudyManager()
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            100)
            sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
            sm.add_study_arm("S001", "Drug A", 1)
            sm.add_site("S001", "Leicester Royal", 50)
            sm.change_study_status("S001", "Recruiting", 0)
            if enrolled >= 1:
                sm.change_study_status("S001", "Active", enrolled)
                self.assertEqual("Active", sm.studies[0]["status"])
            else:
                with self.assertRaises(Exception):
                    sm.change_study_status("S001", "Active", enrolled)


if __name__ == "__main__":
    unittest.main()
