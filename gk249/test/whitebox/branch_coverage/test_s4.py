import unittest

from source.study_manager import StudyManager


# S4: add study arm - branch coverage, every if and loop in add_study_arm
# gets run both ways (true and false)
#
# the branches in add_study_arm:
# B1 study doesnt exist
# B2 study isnt in planning
# B3 the study has no arms list yet (so one gets made)
# B4 arm name is empty
# B5 arm name is over 30 characters
# B6 the loop over arms runs (or gets skipped when there are none)
# B7 another arm already has that name
# B8 ratio is under 1 or over 5
# B9 the study already has 4 arms
# B10 its a placebo arm and the ratio isnt 1
class TestAddStudyArm(unittest.TestCase):

    # branch coverage: first arm, so B3 is true, the loop is skipped and every
    # other if is false
    def test_first_arm(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "Drug A", 1)
        self.assertEqual(1, len(sm.studies[0]["arms"]))

    # branch coverage: second arm, so B3 is false and the loop runs but B7 is
    # false
    def test_second_arm(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_study_arm("S001", "Drug B", 2)
        self.assertEqual(2, len(sm.studies[0]["arms"]))

    # branch coverage: B10 false - placebo arm with a ratio of 1 is fine
    def test_b10_placebo_ratio_1(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "Placebo", 1)
        self.assertEqual("Placebo", sm.studies[0]["arms"][0]["name"])

    # branch coverage: B1 true - study doesnt exist
    def test_b1_not_found(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.add_study_arm("S009", "Drug A", 1)

    # branch coverage: B2 true - study isnt in planning
    def test_b2_not_planning(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Drug A", 1)

    # branch coverage: B4 true - arm name is empty
    def test_b4_empty_name(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "", 1)

    # branch coverage: B5 true - arm name is 31 characters
    def test_b5_long_name(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        name = "a" * 31
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", name, 1)

    # branch coverage: B7 true - same name already used (different capitals)
    def test_b7_duplicate(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "Drug A", 1)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "DRUG A", 1)

    # branch coverage: B8 true - ratio under 1 (left side of the or)
    def test_b8_ratio_low(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Drug A", 0)

    # branch coverage: B8 true - ratio over 5 (right side of the or)
    def test_b8_ratio_high(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Drug A", 6)

    # branch coverage: B9 true - already has 4 arms
    def test_b9_four_arms(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_study_arm("S001", "Drug B", 1)
        sm.add_study_arm("S001", "Drug C", 1)
        sm.add_study_arm("S001", "Drug D", 1)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Drug E", 1)

    # branch coverage: B10 true - placebo arm with a ratio of 2
    def test_b10_placebo_ratio_2(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_study_arm("S001", "Placebo", 2)


if __name__ == "__main__":
    unittest.main()
