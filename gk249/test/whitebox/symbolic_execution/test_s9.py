import unittest

from source.study_manager import StudyManager


# S9: study summary report - symbolic execution
# checks go in order and it stops at the first problem, no loops
# joined = enrolled + withdrawn + completed, as a % of the target
#
# path 1: the study id doesnt exist -> error
# path 2: the date isnt writen like 2027-03-01 -> error
# path 3: the date is before the study started -> error
# path 4: one of the people counts is negative -> error
# path 5: one of the event counts is negative -> error
# path 6: more serious events than events overall -> error
# path 7: all fine and 100% or more joined -> Target met
# path 8: all fine and 75 to 99% joined -> On track
# path 9: all fine ad 25 to 74% joined -> Behind
# path 10: all fine and under 25% joined -> At risk
class TestStudySummaryReport(unittest.TestCase):

    # symbolic execution: path 1 - no study with that id
    def test_path_1(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "2027-03-01", 30, 5, 10, 4, 1)

    # symbolic execution: path 2 - date written as yesterday
    def test_path_2(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "yesterday", 30, 5, 10, 4, 1)

    # symbolic execution: path 3 - date is before the start
    def test_path_3(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "2026-12-25", 30, 5, 10, 4, 1)

    # symbolic execution: path 4 - completed is -3
    def test_path_4(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "2027-03-01", 30, 5, -3, 4, 1)

    # symbolic execution: path 5 - adverse events is -1
    def test_path_5(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "2027-03-01", 30, 5, 10, -1, 0)

    # symbolic execution: path 6 - 6 serious events but only 2 events
    def test_path_6(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "2027-03-01", 30, 5, 10, 2, 6)

    # symbolic execution: path 7 - 120 recruited so 120% joined
    def test_path_7(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 100, 10, 10, 4,
                                         1)
        self.assertEqual("Target met", report["recruitment_label"])

    # symbolic execution: path 8 - 90 recruited so 90% joined
    def test_path_8(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 70, 10, 10, 4,
                                         1)
        self.assertEqual("On track", report["recruitment_label"])

    # symbolic execution: path 9 - 45 recruited so 45% joined
    def test_path_9(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 30, 5, 10, 4, 1)
        self.assertEqual("Behind", report["recruitment_label"])

    # symbolic execution: path 10 - 10 recruited so 10% joined
    def test_path_10(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 5, 2, 3, 4, 1)
        self.assertEqual("At risk", report["recruitment_label"])


if __name__ == "__main__":
    unittest.main()
