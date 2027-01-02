import unittest

from source.study_manager import StudyManager


# S1: create study - concolic testing
# start with a normal input, then flip one check at a time
#
# run 1: normal study -> created
# run 2: target 0 -> error
# run 3: end date before the start -> error
# run 4: start date in the wrong format -> error
# run 5: phase 0 -> error
# run 6: same title already saved -> error
# run 7: title 100 characters -> error
# run 8: title empty -> error
# run 9: normal study with 1 other study already there -> created


class TestCreateStudy(unittest.TestCase):

    # concolic testing: run 1 - normal input, passes every check
    def test_run_1(self):
        sm = StudyManager()
        study_id = sm.create_study("Asthma Trial", 2, "2027-01-10",
                                   "2027-06-01", 100)
        self.assertEqual("S001", study_id)

    # concolic testing: run 2 - target flipped to 0
    def test_run_2(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 0)

    # concolic testing: run 3 - end date flipped to before the start
    def test_run_3(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-01-05", 100)

    # concolic testing: run 4 - start date flipped to the wrong format
    def test_run_4(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 2, "10/01/2027", "2027-06-01", 100)

    # concolic testing: run 5 - phase flipped to 0
    def test_run_5(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 0, "2027-01-10", "2027-06-01", 100)

    # concolic testing: run 6 - duplicate check flipped, same title saved first
    def test_run_6(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)

    # concolic testing: run 7 - title length flipped to 100
    def test_run_7(self):
        sm = StudyManager()
        title = "a" * 100
        with self.assertRaises(Exception):
            sm.create_study(title, 2, "2027-01-10", "2027-06-01", 100)

    # concolic testing: run 8 - title flipped to empty
    def test_run_8(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("", 2, "2027-01-10", "2027-06-01", 100)

    # concolic testing: run 9 - loop flipped to run once with a different study
    def test_run_9(self):
        sm = StudyManager()
        sm.create_study("Diabetes Study", 2, "2027-01-10", "2027-06-01", 100)
        study_id = sm.create_study("Asthma Trial", 2, "2027-01-10",
                                   "2027-06-01", 100)
        self.assertEqual("S002", study_id)


if __name__ == "__main__":
    unittest.main()
