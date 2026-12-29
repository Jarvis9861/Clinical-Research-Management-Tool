import unittest

from source.study_manager import StudyManager


# S3: set eligibility criteria - tests on and either side of each limit
class TestSetEligibilityCriteria(unittest.TestCase):

    # boundary value: minimum age minus 1 (error)
    def test_minimum_age_minus_1(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", -1, 65, "Any", [])

    # boundary value: minimum age 0 (valid)
    def test_minimum_age_0(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 0, 65, "Any", [])
        self.assertEqual(0, sm.studies[0]["criteria"]["min_age"])

    # boundary value: maximum age 120 (valid)
    def test_maximum_age_120(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 120, "Any", [])
        self.assertEqual(120, sm.studies[0]["criteria"]["max_age"])

    # boundary value: maximum age 121 (error)
    def test_maximum_age_121(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 121, "Any", [])

    # boundary value: minimum age equal to maximum age (valid)
    def test_minimum_age_equal_to_maximum_age(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 40, 40, "Any", [])
        self.assertEqual(40, sm.studies[0]["criteria"]["min_age"])

    # boundary value: minimum age one above maximum age (error)
    def test_minimum_age_one_above_maximum_age(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 41, 40, "Any", [])

    # boundary value: 10 conditions (valid)
    def test_10_conditions(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        conditions = ["Asthma"] * 10
        sm.set_eligibility_criteria("S001", 18, 65, "Any", conditions)
        criteria = sm.studies[0]["criteria"]
        self.assertEqual(10, len(criteria["excluded_conditions"]))

    # boundary value: 11 conditions (error)
    def test_11_conditions(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        conditions = ["Asthma"] * 11
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 65, "Any", conditions)


if __name__ == "__main__":
    unittest.main()
