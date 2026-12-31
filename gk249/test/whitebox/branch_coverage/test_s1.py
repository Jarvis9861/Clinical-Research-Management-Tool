import unittest

from source.study_manager import StudyManager


# S1: create study - branch coverage, every if and loop in create_study
# gets run both ways (true and false)
#
# the branches in create_study:
# B1 title is empty
# B2 title is 100 characters or more
# B3 the loop over studies runs (or gets skipped when there are none)
# B4 another study already has the same title
# B5 phase is under 1 or over 4
# B6 a date cant be read (the except part)
# B7 end date isnt after the start date
# B8 target is under 1 or over 1000
class TestCreateStudy(unittest.TestCase):

    # branch coverage: every if is false and the loop is skipped as theres no
    # studies yet
    def test_all_false_no_studies(self):
        sm = StudyManager()
        study_id = sm.create_study("Asthma Trial", 2, "2027-01-10",
                                   "2027-06-01", 100)
        self.assertEqual("S001", study_id)

    # branch coverage: loop runs but the other title is different so B4 is
    # false
    def test_loop_runs_no_duplicate(self):
        sm = StudyManager()
        sm.create_study("Diabetes Study", 2, "2027-01-10", "2027-06-01", 100)
        study_id = sm.create_study("Asthma Trial", 2, "2027-01-10",
                                   "2027-06-01", 100)
        self.assertEqual("S002", study_id)

    # branch coverage: B1 true - title is empty
    def test_b1_empty_title(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("", 2, "2027-01-10", "2027-06-01", 100)

    # branch coverage: B2 true - title is 100 characters
    def test_b2_long_title(self):
        sm = StudyManager()
        title = "a" * 100
        with self.assertRaises(Exception):
            sm.create_study(title, 2, "2027-01-10", "2027-06-01", 100)

    # branch coverage: B4 true - same title already used (different capitals)
    def test_b4_duplicate(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.create_study("ASTHMA TRIAL", 2, "2027-01-10", "2027-06-01", 100)

    # branch coverage: B5 true - phase under 1 (left side of the or)
    def test_b5_phase_low(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 0, "2027-01-10", "2027-06-01", 100)

    # branch coverage: B5 true - phase over 4 (right side of the or)
    def test_b5_phase_high(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 5, "2027-01-10", "2027-06-01", 100)

    # branch coverage: B6 true - start date cant be read so the except runs
    def test_b6_bad_date(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 2, "10/01/2027", "2027-06-01", 100)

    # branch coverage: B7 true - end date is the same as the start date
    def test_b7_end_not_after(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-01-10", 100)

    # branch coverage: B8 true - target under 1 (left side of the or)
    def test_b8_target_low(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 0)

    # branch coverage: B8 true - target over 1000 (right side of the or)
    def test_b8_target_high(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            1001)


if __name__ == "__main__":
    unittest.main()
