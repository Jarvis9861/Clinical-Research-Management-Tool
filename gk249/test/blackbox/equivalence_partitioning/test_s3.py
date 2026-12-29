import unittest

from source.study_manager import StudyManager


# S3: set eligibility criteria - one test for each TSL test frame (s3.tsl)
class TestSetEligibilityCriteria(unittest.TestCase):

    # category partition: sex any no conditions (valid)
    def test_sex_any_no_conditions(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        criteria = sm.studies[0]["criteria"]
        self.assertEqual("Any", criteria["sex"])
        self.assertEqual([], criteria["excluded_conditions"])

    # category partition: sex any some conditions (valid)
    def test_sex_any_some_conditions(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", ["Diabetes"])
        criteria = sm.studies[0]["criteria"]
        self.assertEqual("Any", criteria["sex"])
        self.assertEqual(["Diabetes"], criteria["excluded_conditions"])

    # category partition: sex m no conditions (valid)
    def test_sex_m_no_conditions(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "M", [])
        criteria = sm.studies[0]["criteria"]
        self.assertEqual("M", criteria["sex"])
        self.assertEqual([], criteria["excluded_conditions"])

    # category partition: sex m some conditions (valid)
    def test_sex_m_some_conditions(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "M", ["Diabetes"])
        criteria = sm.studies[0]["criteria"]
        self.assertEqual("M", criteria["sex"])
        self.assertEqual(["Diabetes"], criteria["excluded_conditions"])

    # category partition: sex f no conditions (valid)
    def test_sex_f_no_conditions(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "F", [])
        criteria = sm.studies[0]["criteria"]
        self.assertEqual("F", criteria["sex"])
        self.assertEqual([], criteria["excluded_conditions"])

    # category partition: sex f some conditions (valid)
    def test_sex_f_some_conditions(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "F", ["Diabetes"])
        criteria = sm.studies[0]["criteria"]
        self.assertEqual("F", criteria["sex"])
        self.assertEqual(["Diabetes"], criteria["excluded_conditions"])

    # category partition: study not found (error)
    def test_study_not_found(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S999", 18, 65, "Any", [])

    # category partition: study not in planning (error)
    def test_study_not_in_planning(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Recruiting"
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        self.assertEqual(False, "criteria" in sm.studies[0])

    # category partition: minimum age below 0 (error)
    def test_minimum_age_below_0(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", -10, 65, "Any", [])

    # category partition: minimum age above maximum age (error)
    def test_minimum_age_above_maximum_age(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 70, 30, "Any", [])
        self.assertEqual(False, "criteria" in sm.studies[0])

    # category partition: maximum age above 120 (error)
    def test_maximum_age_above_120(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 200, "Any", [])

    # category partition: sex invalid (error)
    def test_sex_invalid(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 65, "X", [])

    # category partition: more than 10 conditions (error)
    def test_more_than_10_conditions(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        conditions = ["Asthma"] * 15
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 65, "Any", conditions)

    # category partition: blank condition (error)
    def test_blank_condition(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        conditions = ["Diabetes", ""]
        with self.assertRaises(Exception):
            sm.set_eligibility_criteria("S001", 18, 65, "Any", conditions)
        self.assertEqual(False, "criteria" in sm.studies[0])


if __name__ == "__main__":
    unittest.main()
