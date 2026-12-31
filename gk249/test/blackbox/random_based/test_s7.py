import random
import unittest

from source.study_manager import StudyManager


# S7: close study - random inputs, checked against what the user story says
class TestCloseStudy(unittest.TestCase):

    # random based: 50 goes with random amounts of open stuff (0 to 2 each),
    # it should only close when everything is 0
    def test_random_open_counts(self):
        random.seed(7)
        for i in range(50):
            enrolled = random.randint(0, 2)
            visits = random.randint(0, 2)
            events = random.randint(0, 2)
            queries = random.randint(0, 2)
            sm = StudyManager()
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            100)
            sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
            sm.add_study_arm("S001", "Drug A", 1)
            sm.add_site("S001", "Leicester Royal", 50)
            sm.change_study_status("S001", "Recruiting", 0)
            sm.change_study_status("S001", "Active", 1)
            if enrolled + visits + events + queries == 0:
                sm.close_study("S001", "2027-05-01", 10, enrolled, visits,
                               events, queries)
                self.assertEqual("Closed", sm.studies[0]["status"])
            else:
                with self.assertRaises(Exception):
                    sm.close_study("S001", "2027-05-01", 10, enrolled,
                                   visits, events, queries)
                self.assertEqual("Active", sm.studies[0]["status"])

    # random based: 50 random closing days in january 2027, the study
    # starts on the 10th so anything before that should fail
    def test_random_closing_date(self):
        random.seed(8)
        for i in range(50):
            day = random.randint(1, 31)
            today = "2027-01-" + str(day).zfill(2)
            sm = StudyManager()
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            100)
            sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
            sm.add_study_arm("S001", "Drug A", 1)
            sm.add_site("S001", "Leicester Royal", 50)
            sm.change_study_status("S001", "Recruiting", 0)
            sm.change_study_status("S001", "Active", 1)
            if day >= 10:
                sm.close_study("S001", today, 10, 0, 0, 0, 0)
                self.assertEqual("Closed", sm.studies[0]["status"])
            else:
                with self.assertRaises(Exception):
                    sm.close_study("S001", today, 10, 0, 0, 0, 0)


if __name__ == "__main__":
    unittest.main()
