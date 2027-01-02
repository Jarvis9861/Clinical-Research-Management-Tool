import unittest

from source.study_manager import StudyManager


# S3: set eligibility criteria - symbolic execution
# the inputs are treated as symbols (MIN, MAX, SEX, X = list of excluded
# conditions). the loop over X is limited to 0 or 1 times round.
#
# path 1: no study with that id                          -> error
# path 2: study found but not in Planning                -> error
# path 3: ...MIN < 0 or MIN > 120                        -> error
# path 4: ...MIN ok and (MAX < 0 or MAX > 120)           -> error
# path 5: ...MAX ok and MIN > MAX                        -> error
# path 6: ...MIN <= MAX and SEX not in Any, M, F          -> error
# path 7: ...SEX ok and len(X) > 10                      -> error
# path 8: ...len(X) == 0                                 -> criteria saved
# path 9: ...len(X) == 1 and X[0] == ""                  -> error
# path 10: ...len(X) == 1 and X[0] != ""                 -> criteria saved
class TestSetEligibilityCriteria(unittest.TestCase):

    # symbolic execution: path 1 - no study with that id
    def test_path_1(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 65, "Any", [])

    # symbolic execution: path 2 - study is Active
    def test_path_2(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 65, "Any", [])

    # symbolic execution: path 3 - MIN is 150
    def test_path_3(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 150, 150, "Any", [])

    # symbolic execution: path 4 - MAX is -5
    def test_path_4(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 0, -5, "Any", [])

    # symbolic execution: path 5 - MIN is 40 and MAX is 30
    def test_path_5(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 40, 30, "Any", [])

    # symbolic execution: path 6 - SEX is Both
    def test_path_6(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 65, "Both", [])

    # symbolic execution: path 7 - X has 12 conditions
    def test_path_7(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        conditions = ["Asthma"] * 12
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 65, "Any", conditions)

    # symbolic execution: path 8 - X is empty
    def test_path_8(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        self.assertEqual([], sm.studies[0]["criteria"]["excluded_conditions"])

    # symbolic execution: path 9 - X has 1 blank condition
    def test_path_9(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 65, "Any", [""])

    # symbolic execution: path 10 - X has 1 real condition
    def test_path_10(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", ["Asthma"])
        self.assertEqual(["Asthma"],
                         sm.studies[0]["criteria"]["excluded_conditions"])


if __name__ == "__main__":
    unittest.main()
