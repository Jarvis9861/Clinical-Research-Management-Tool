import unittest

from source.study_manager import StudyManager


# S4: add study arm - one test for each TSL test frame (s4.tsl)
class TestAddStudyArm(unittest.TestCase):

    # category partition: normal name ratio 1 (valid)
    def test_normal_name_ratio_1(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "Drug A", 1)
        self.assertEqual("Drug A", sm.studies[0]["arms"][0]["name"])
        self.assertEqual(1, sm.studies[0]["arms"][0]["ratio"])

    # category partition: normal name ratio 2 to 5 (valid)
    def test_normal_name_ratio_2_to_5(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "Drug A", 3)
        self.assertEqual("Drug A", sm.studies[0]["arms"][0]["name"])
        self.assertEqual(3, sm.studies[0]["arms"][0]["ratio"])

    # category partition: placebo with ratio 1 (valid)
    def test_placebo_with_ratio_1(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "Placebo", 1)
        self.assertEqual("Placebo", sm.studies[0]["arms"][0]["name"])

    # category partition: study not found (error)
    def test_study_not_found(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S999", "Drug A", 2)

    # category partition: study not in planning (error)
    def test_study_not_in_planning(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Drug A", 2)

    # category partition: placebo with ratio above 1 (error)
    def test_placebo_with_ratio_above_1(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Placebo", 3)
        self.assertEqual(0, len(sm.studies[0]["arms"]))

    # category partition: name empty (error)
    def test_name_empty(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "", 2)

    # category partition: name too long (error)
    def test_name_too_long(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "A" * 50, 2)

    # category partition: name same as existing arm (error)
    def test_name_same_as_existing_arm(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "Drug A", 2)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "drug a", 1)
        self.assertEqual(1, len(sm.studies[0]["arms"]))

    # category partition: ratio below 1 (error)
    def test_ratio_below_1(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Drug A", -3)

    # category partition: ratio above 5 (error)
    def test_ratio_above_5(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Drug A", 9)

    # category partition: already 4 arms (error)
    def test_already_4_arms(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "A", 1)
        sm.add_study_arm("S001", "B", 1)
        sm.add_study_arm("S001", "C", 1)
        sm.add_study_arm("S001", "D", 1)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "E", 1)
        self.assertEqual(4, len(sm.studies[0]["arms"]))


if __name__ == "__main__":
    unittest.main()
