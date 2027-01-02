import unittest

from source.study_manager import StudyManager


# S1: create study - symbolic execution
# the inputs are treated as symbols (T = title, P = phase, S = start date,
# E = end date, N = target). each path below is one way through
# create_study, with the condition that has to be true to go down it.
# the loop over studies is limited to 0 or 1 times round.
#
# path 1: T == ""                                     -> error
# path 2: T != "" and len(T) >= 100                   -> error
# path 3: ...and 1 study already has title T          -> error
# path 4: ...no duplicate and (P < 1 or P > 4)        -> error
# path 5: ...1 <= P <= 4 and S or E cant be read      -> error
# path 6: ...dates read and E <= S                    -> error
# path 7: ...E > S and (N < 1 or N > 1000)            -> error
# path 8: ...1 <= N <= 1000, no other studies         -> study created
# path 9: ...1 <= N <= 1000, 1 other study, no clash  -> study created
class TestCreateStudy(unittest.TestCase):

    # symbolic execution: path 1 - T is empty
    def test_path_1(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("", 2, "2027-01-10", "2027-06-01", 100)

    # symbolic execution: path 2 - T is 100 characters
    def test_path_2(self):
        sm = StudyManager()
        title = "a" * 100
        with self.assertRaises(Exception):
            sm.create_study(title, 2, "2027-01-10", "2027-06-01", 100)

    # symbolic execution: path 3 - T matches a study thats already there
    def test_path_3(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)

    # symbolic execution: path 4 - P is 7
    def test_path_4(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 7, "2027-01-10", "2027-06-01", 100)

    # symbolic execution: path 5 - S cant be read as a date
    def test_path_5(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 2, "2027-13-40", "2027-06-01", 100)

    # symbolic execution: path 6 - E is before S
    def test_path_6(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 2, "2027-06-01", "2027-01-10", 100)

    # symbolic execution: path 7 - N is 2000
    def test_path_7(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            2000)

    # symbolic execution: path 8 - all fine and no other studies yet
    def test_path_8(self):
        sm = StudyManager()
        study_id = sm.create_study("Asthma Trial", 2, "2027-01-10",
                                   "2027-06-01", 100)
        self.assertEqual("S001", study_id)

    # symbolic execution: path 9 - all fine with 1 other study already there
    def test_path_9(self):
        sm = StudyManager()
        sm.create_study("Diabetes Study", 2, "2027-01-10", "2027-06-01", 100)
        study_id = sm.create_study("Asthma Trial", 2, "2027-01-10",
                                   "2027-06-01", 100)
        self.assertEqual("S002", study_id)


if __name__ == "__main__":
    unittest.main()
