import unittest

from source.study_manager import StudyManager


# S5: add site - concolic testing
# start with a normal input then flip one check at a time
#
# run 1: Leicester Royal capacity 50 -> added
# run 2: total capacity over twice the target -> error
# run 3: capacity 150 -> error
# run 4: 10 sites already there -> error
# run 5: GLenfeild next to 1 other site -> added
# run 6: same name twice -> error
# run 7: name empty -> error
# run 8: study closed -> error
# run 9: study S009 -> error


class TestAddSite(unittest.TestCase):

    # concolic testing: run 1 - normal site on a new study
    def test_run_1(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Leicester Royal", 50)
        self.assertEqual(1, len(sm.studies[0]["sites"]))

    # concolic testing: run 2 - total capacity flipped over twice the target
    def test_run_2(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Site A", 100)
        sm.add_site("S001", "Site B", 100)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 1)

    # concolic testing: run 3 - capacity flipped to 150
    def test_run_3(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 150)

    # concolic testing: run 4 - sites flipped to 10 already there
    def test_run_4(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        for i in range(10):
            sm.add_site("S001", "Site " + str(i), 1)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 50)

    # concolic testing: run 5 - loop flipped to run once different name
    def test_run_5(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.add_site("S001", "Glenfield", 20)
        self.assertEqual(2, len(sm.studies[0]["sites"]))

    # concolic testing: run 6 - duplicate flipped, same name twice
    def test_run_6(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Leicester Royal", 50)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 50)

    # concolic testing: run 7 - name flipped to empty
    def test_run_7(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_site("S001", "", 50)

    # concolic testing: run 8 - closed fliped, study is CLosed
    def test_run_8(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Closed"
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 50)

    # concolic testing: run 9 - study found flipped to S009
    def test_run_9(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_site("S009", "Leicester Royal", 50)


if __name__ == "__main__":
    unittest.main()
