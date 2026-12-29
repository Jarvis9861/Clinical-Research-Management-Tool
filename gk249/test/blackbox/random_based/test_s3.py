import random
import unittest

from source.study_manager import StudyManager


# S3: set eligibility criteria - random inputs, checked against the
# acceptance criteria
class TestSetEligibilityCriteria(unittest.TestCase):

    # random based: 50 random pairs of ages from -20 to 140
    def test_random_ages(self):
        random.seed(7)
        for i in range(50):
            min_age = random.randint(-20, 140)
            max_age = random.randint(-20, 140)
            sm = StudyManager()
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            100)
            valid = True
            if min_age < 0 or min_age > 120:
                valid = False
            if max_age < 0 or max_age > 120:
                valid = False
            if min_age > max_age:
                valid = False
            if valid:
                sm.set_eligibility_criteria("S001", min_age, max_age, "Any",
                                            [])
                self.assertEqual(min_age,
                                 sm.studies[0]["criteria"]["min_age"])
            else:
                with self.assertRaises(Exception):
                    sm.set_eligibility_criteria("S001", min_age, max_age,
                                                "Any", [])

    # random based: 50 random sex values
    def test_random_sex(self):
        random.seed(8)
        choices = ["Any", "M", "F", "X", "Male", "", "any"]
        for i in range(50):
            sex = random.choice(choices)
            sm = StudyManager()
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            100)
            if sex in ["Any", "M", "F"]:
                sm.set_eligibility_criteria("S001", 18, 65, sex, [])
                self.assertEqual(sex, sm.studies[0]["criteria"]["sex"])
            else:
                with self.assertRaises(Exception):
                    sm.set_eligibility_criteria("S001", 18, 65, sex, [])

    # random based: 50 random numbers of conditions from 0 to 20
    def test_random_number_of_conditions(self):
        random.seed(9)
        for i in range(50):
            amount = random.randint(0, 20)
            conditions = ["Asthma"] * amount
            sm = StudyManager()
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            100)
            if amount <= 10:
                sm.set_eligibility_criteria("S001", 18, 65, "Any",
                                            conditions)
                criteria = sm.studies[0]["criteria"]
                self.assertEqual(amount,
                                 len(criteria["excluded_conditions"]))
            else:
                with self.assertRaises(Exception):
                    sm.set_eligibility_criteria("S001", 18, 65, "Any",
                                                conditions)


if __name__ == "__main__":
    unittest.main()
