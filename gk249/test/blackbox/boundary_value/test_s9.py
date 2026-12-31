import unittest

from source.study_manager import StudyManager


# S9: study summary report - tests right on and either side of each limit
class TestStudySummaryReport(unittest.TestCase):

    # boundary value: exactly 100% is target met (valid)
    def test_100_percent(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 100, 0, 0, 4, 1)
        self.assertEqual("Target met", report["recruitment_label"])

    # boundary value: 99% is just under target met (valid)
    def test_99_percent(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 99, 0, 0, 4, 1)
        self.assertEqual("On track", report["recruitment_label"])

    # boundary value: exactly 75% is on track (valid)
    def test_75_percent(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 75, 0, 0, 4, 1)
        self.assertEqual("On track", report["recruitment_label"])

    # boundary value: 74% is just under on track (valid)
    def test_74_percent(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 74, 0, 0, 4, 1)
        self.assertEqual("Behind", report["recruitment_label"])

    # boundary value: exactly 25% is behind (valid)
    def test_25_percent(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 25, 0, 0, 4, 1)
        self.assertEqual("Behind", report["recruitment_label"])

    # boundary value: 24% is just under behind (valid)
    def test_24_percent(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 24, 0, 0, 4, 1)
        self.assertEqual("At risk", report["recruitment_label"])

    # boundary value: nobody recruited yet is 0% (valid)
    def test_0_percent(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 0, 0, 0, 4, 1)
        self.assertEqual("At risk", report["recruitment_label"])

    # boundary value: report on the same day the study starts (valid)
    def test_on_start_date(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-01-10", 30, 5, 10, 4, 1)
        self.assertEqual("Behind", report["recruitment_label"])

    # boundary value: report the day before the study starts (error)
    def test_day_before_start(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "2027-01-09", 30, 5, 10, 4, 1)

    # boundary value: serious events the same as all events (valid)
    def test_serious_equals_total(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 30, 5, 10, 3, 3)
        self.assertEqual(3, report["serious_events"])

    # boundary value: serious events 1 more than all events (error)
    def test_serious_one_more(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "2027-03-01", 30, 5, 10, 3, 4)

    # boundary value: enrolled count of -1 (error)
    def test_enrolled_minus_1(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "2027-03-01", -1, 5, 10, 4, 1)


if __name__ == "__main__":
    unittest.main()
