import unittest

from source.study_manager import StudyManager


# S4: add study arm - tests on and either side of each limit
class TestAddStudyArm(unittest.TestCase):

    # boundary value: name 1 character (valid)
    def test_name_1_character(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "A", 2)
        self.assertEqual(1, len(sm.studies[0]["arms"]))

    # boundary value: name 30 characters (valid)
    def test_name_30_characters(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "A" * 30, 2)
        self.assertEqual(1, len(sm.studies[0]["arms"]))

    # boundary value: name 31 characters (error)
    def test_name_31_characters(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "A" * 31, 2)

    # boundary value: ratio 0 (error)
    def test_ratio_0(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Drug A", 0)

    # boundary value: ratio 1 (valid)
    def test_ratio_1(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "Drug A", 1)
        self.assertEqual(1, sm.studies[0]["arms"][0]["ratio"])

    # boundary value: ratio 5 (valid)
    def test_ratio_5(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "Drug A", 5)
        self.assertEqual(5, sm.studies[0]["arms"][0]["ratio"])

    # boundary value: ratio 6 (error)
    def test_ratio_6(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Drug A", 6)

    # boundary value: placebo ratio 2 (error)
    def test_placebo_ratio_2(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Placebo", 2)

    # boundary value: fourth arm (valid)
    def test_fourth_arm(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "A", 1)
        sm.add_study_arm("S001", "B", 1)
        sm.add_study_arm("S001", "C", 1)
        sm.add_study_arm("S001", "D", 1)
        self.assertEqual(4, len(sm.studies[0]["arms"]))

    # boundary value: fifth arm (error)
    def test_fifth_arm(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "A", 1)
        sm.add_study_arm("S001", "B", 1)
        sm.add_study_arm("S001", "C", 1)
        sm.add_study_arm("S001", "D", 1)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "E", 1)


if __name__ == "__main__":
    unittest.main()
