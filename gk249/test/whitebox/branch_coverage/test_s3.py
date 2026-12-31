import unittest

from source.study_manager import StudyManager


# S3: set eligibility criteria - branch coverage, every if and loop in
# set_eligibility_criteria gets run both ways (true and false)
#
# the branches in set_eligibility_criteria:
# B1 study doesnt exist
# B2 study isnt in planning
# B3 min age is under 0 or over 120
# B4 max age is under 0 or over 120
# B5 min age is higher than max age
# B6 sex isnt Any, M or F
# B7 more than 10 excluded conditions
# B8 the loop over conditions runs (or gets skipped when the list is empty)
# B9 one of the conditions is blank
class TestSetEligibilityCriteria(unittest.TestCase):

    # branch coverage: every if is false and the loop is skipped (no
    # conditions)
    def test_all_false_no_conditions(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        self.assertEqual(18, sm.studies[0]["criteria"]["min_age"])

    # branch coverage: loop runs and none of the conditions are blank so B9 is
    # false
    def test_loop_runs_no_blank(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", ["Asthma",
                                    "Diabetes"])
        self.assertEqual(["Asthma", "Diabetes"],
                         sm.studies[0]["criteria"]["excluded_conditions"])

    # branch coverage: B1 true - study doesnt exist
    def test_b1_not_found(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S009", 18, 65, "Any", [])

    # branch coverage: B2 true - study isnt in planning
    def test_b2_not_planning(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Recruiting"
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 65, "Any", [])

    # branch coverage: B3 true - min age under 0 (left side of the or)
    def test_b3_min_low(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", -1, 65, "Any", [])

    # branch coverage: B3 true - min age over 120 (right side of the or)
    def test_b3_min_high(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 121, 121, "Any", [])

    # branch coverage: B4 true - max age under 0 (left side of the or)
    def test_b4_max_low(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 0, -1, "Any", [])

    # branch coverage: B4 true - max age over 120 (right side of the or)
    def test_b4_max_high(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 121, "Any", [])

    # branch coverage: B5 true - min age is higher than max age
    def test_b5_min_above_max(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 70, 65, "Any", [])

    # branch coverage: B6 true - sex isnt Any, M or F
    def test_b6_bad_sex(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 65, "X", [])

    # branch coverage: B7 true - 11 excluded conditions
    def test_b7_too_many(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        conditions = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k"]
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 65, "Any", conditions)

    # branch coverage: B9 true - one of the conditions is blank
    def test_b9_blank_condition(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 65, "Any", ["Asthma", ""])


if __name__ == "__main__":
    unittest.main()
