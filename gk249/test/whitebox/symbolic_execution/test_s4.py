import unittest

from source.study_manager import StudyManager


# S4: add study arm - symbolic execution
# the inputs are treated as symbols (NAME = arm name, R = ratio) and A is
# the list of arms the study already has. the loop over A is limited to
# 0 or 1 times round, apart from path 7 which needs 4 arms there already.
#
# path 1: no study with that id                          -> error
# path 2: study found but not in Planning                -> error
# path 3: ...NAME == ""                                  -> error
# path 4: ...NAME != "" and len(NAME) > 30               -> error
# path 5: ...len(A) == 1 and A[0] has the same name      -> error
# path 6: ...no clash and (R < 1 or R > 5)               -> error
# path 7: ...1 <= R <= 5 and len(A) >= 4                 -> error
# path 8: ...NAME has placebo in it and R != 1           -> error
# path 9: ...all fine and A was empty                    -> arm added
# path 10: ...all fine and A had 1 different arm         -> arm added
class TestAddStudyArm(unittest.TestCase):

    # symbolic execution: path 1 - no study with that id
    def test_path_1(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Drug A", 1)

    # symbolic execution: path 2 - study is Recruiting
    def test_path_2(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Recruiting"
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Drug A", 1)

    # symbolic execution: path 3 - NAME is empty
    def test_path_3(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "", 1)

    # symbolic execution: path 4 - NAME is 40 characters
    def test_path_4(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        name = "a" * 40
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", name, 1)

    # symbolic execution: path 5 - NAME matches the arm thats there
    def test_path_5(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "Drug A", 1)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Drug A", 1)

    # symbolic execution: path 6 - R is 9
    def test_path_6(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Drug A", 9)

    # symbolic execution: path 7 - A already has 4 arms
    def test_path_7(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "Arm 1", 1)
        sm.add_study_arm("S001", "Arm 2", 1)
        sm.add_study_arm("S001", "Arm 3", 1)
        sm.add_study_arm("S001", "Arm 4", 1)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Arm 5", 1)

    # symbolic execution: path 8 - placebo arm with R of 3
    def test_path_8(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Placebo Group", 3)

    # symbolic execution: path 9 - first arm added
    def test_path_9(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "Drug A", 1)
        self.assertEqual([{"name": "Drug A", "ratio": 1}],
                         sm.studies[0]["arms"])

    # symbolic execution: path 10 - second arm added next to a different one
    def test_path_10(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_study_arm("S001", "Drug B", 2)
        self.assertEqual(2, len(sm.studies[0]["arms"]))


if __name__ == "__main__":
    unittest.main()
