import random
import unittest

from source.study_manager import StudyManager


# S4: add study arm - random inputs, checked against the acceptance criteria
class TestAddStudyArm(unittest.TestCase):

    # random based: 50 random ratios from -3 to 9 with random arm names
    def test_random_ratios_and_names(self):
        random.seed(10)
        names = ["Drug A", "Drug B", "Placebo", "placebo arm"]
        for i in range(50):
            ratio = random.randint(-3, 9)
            name = random.choice(names)
            sm = StudyManager()
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            100)
            valid = ratio >= 1 and ratio <= 5
            if "placebo" in name.lower() and ratio != 1:
                valid = False
            if valid:
                sm.add_study_arm("S001", name, ratio)
                self.assertEqual(ratio, sm.studies[0]["arms"][0]["ratio"])
            else:
                with self.assertRaises(Exception):
                    sm.add_study_arm("S001", name, ratio)

    # random based: 50 random name lengths from 0 to 50
    def test_random_name_lengths(self):
        random.seed(11)
        for i in range(50):
            length = random.randint(0, 50)
            sm = StudyManager()
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            100)
            if length >= 1 and length <= 30:
                sm.add_study_arm("S001", "A" * length, 2)
                self.assertEqual(1, len(sm.studies[0]["arms"]))
            else:
                with self.assertRaises(Exception):
                    sm.add_study_arm("S001", "A" * length, 2)

    # random based: 20 random numbers of arms from 1 to 8
    def test_random_number_of_arms(self):
        random.seed(12)
        for i in range(20):
            amount = random.randint(1, 8)
            sm = StudyManager()
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            100)
            added = 0
            for number in range(amount):
                if number < 4:
                    sm.add_study_arm("S001", "Arm " + str(number), 1)
                    added = added + 1
                else:
                    with self.assertRaises(Exception):
                        sm.add_study_arm("S001", "Arm " + str(number), 1)
            self.assertEqual(added, len(sm.studies[0]["arms"]))


if __name__ == "__main__":
    unittest.main()
