import unittest

from source.study_manager import StudyManager


# S4: add study arm - concolic testing
# start with a normal input, then flip one check at a time
#
# run 1: Drug A ratio 1 -> added
# run 2: placebo with ratio 2 -> error
# run 3: 4 arms already there -> error
# run 4: ratio 6 -> error
# run 5: Drug B next to Drug A -> added
# run 6: Drug A twice -> error
# run 7: name 31 characters -> error
# run 8: name empty -> error
# run 9: study already active -> error
# run 10: study S009 -> error


class TestAddStudyArm(unittest.TestCase):

    # concolic testing: run 1 - normal arm on a new study
    def test_run_1(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "Drug A", 1)
        self.assertEqual(1, len(sm.studies[0]["arms"]))

    # concolic testing: run 2 - placebo flipped with ratio 2
    def test_run_2(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Placebo", 2)

    # concolic testing: run 3 - arms flipped to 4 already there
    def test_run_3(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "Arm 1", 1)
        sm.add_study_arm("S001", "Arm 2", 1)
        sm.add_study_arm("S001", "Arm 3", 1)
        sm.add_study_arm("S001", "Arm 4", 1)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Drug A", 1)

    # concolic testing: run 4 - ratio flipped to 6
    def test_run_4(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Drug A", 6)

    # concolic testing: run 5 - loop flipped to run once, different name
    def test_run_5(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_study_arm("S001", "Drug B", 1)
        self.assertEqual(2, len(sm.studies[0]["arms"]))

    # concolic testing: run 6 - duplicate flipped, same name twice
    def test_run_6(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "Drug A", 1)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Drug A", 1)

    # concolic testing: run 7 - name length flipped to 31
    def test_run_7(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        name = "a" * 31
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", name, 1)

    # concolic testing: run 8 - name flipped to empty
    def test_run_8(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "", 1)

    # concolic testing: run 9 - planning flipped, study is Active
    def test_run_9(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Drug A", 1)

    # concolic testing: run 10 - study found flipped to S009
    def test_run_10(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S009", "Drug A", 1)


if __name__ == "__main__":
    unittest.main()
