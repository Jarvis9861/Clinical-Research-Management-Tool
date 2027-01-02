import unittest

from source.study_manager import StudyManager


# S3: set eligibility criteria - concolic testing
# start with a normal input, then flip one check at a time
#
# run 1: ages 18 to 65, Any, 1 condition -> saved
# run 2: blank condition -> error
# run 3: no conditions -> saved
# run 4: 11 conditions -> error
# run 5: sex X -> error
# run 6: min age higher than max -> error
# run 7: max age 130 -> error
# run 8: min age -1 -> error
# run 9: study already recruiting -> error
# run 10: study S009 -> error


class TestSetEligibilityCriteria(unittest.TestCase):

    # concolic testing: run 1 - normal input with 1 condition
    def test_run_1(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", ["Asthma"])
        self.assertEqual(["Asthma"],
                         sm.studies[0]["criteria"]["excluded_conditions"])

    # concolic testing: run 2 - condition flipped to blank
    def test_run_2(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 65, "Any", [""])

    # concolic testing: run 3 - loop flipped so it doesnt run
    def test_run_3(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        self.assertEqual([], sm.studies[0]["criteria"]["excluded_conditions"])

    # concolic testing: run 4 - conditions flipped to 11
    def test_run_4(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        conditions = ["Asthma"] * 11
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 65, "Any", conditions)

    # concolic testing: run 5 - sex flipped to X
    def test_run_5(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 65, "X", [])

    # concolic testing: run 6 - min flipped above max
    def test_run_6(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 70, 65, "Any", [])

    # concolic testing: run 7 - max age flipped to 130
    def test_run_7(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 130, "Any", [])

    # concolic testing: run 8 - min age flipped to -1
    def test_run_8(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", -1, 65, "Any", [])

    # concolic testing: run 9 - planning flipped, study is Recruiting
    def test_run_9(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Recruiting"
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 65, "Any", [])

    # concolic testing: run 10 - study found flipped to S009
    def test_run_10(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S009", 18, 65, "Any", [])


if __name__ == "__main__":
    unittest.main()
