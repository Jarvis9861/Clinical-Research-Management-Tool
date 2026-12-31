import unittest

from source.study_manager import StudyManager


# S9: study summary report - one test for each frame in s9.tsl
class TestStudySummaryReport(unittest.TestCase):

    # category partition: shows the right title, status and counts (valid)
    def test_report_details(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 30, 5, 10, 4, 1)
        self.assertEqual("Asthma Trial", report["title"])
        self.assertEqual("Planning", report["status"])
        self.assertEqual(30, report["enrolled"])
        self.assertEqual(5, report["withdrawn"])
        self.assertEqual(10, report["completed"])
        self.assertEqual(4, report["adverse_events"])
        self.assertEqual(1, report["serious_events"])

    # category partition: recruited 100% or more, so target met (valid)
    def test_target_met(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 80, 10, 20, 4,
                                         1)
        self.assertEqual(110.0, report["recruitment_percent"])
        self.assertEqual("Target met", report["recruitment_label"])

    # category partition: recruited 75% to 99%, so on track (valid)
    def test_on_track(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 60, 10, 10, 4,
                                         1)
        self.assertEqual(80.0, report["recruitment_percent"])
        self.assertEqual("On track", report["recruitment_label"])

    # category partition: recruited 25% to 74%, so behind (valid)
    def test_behind(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 30, 5, 10, 4, 1)
        self.assertEqual(45.0, report["recruitment_percent"])
        self.assertEqual("Behind", report["recruitment_label"])

    # category partition: recruited under 25%, so at risk (valid)
    def test_at_risk(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 10, 2, 3, 4, 1)
        self.assertEqual(15.0, report["recruitment_percent"])
        self.assertEqual("At risk", report["recruitment_label"])

    # category partition: study id doesnt exist (error)
    def test_study_not_found(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S002", "2027-03-01", 30, 5, 10, 4, 1)

    # category partition: report date not written as YYYY-MM-DD (error)
    def test_date_wrong_format(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "01/03/2027", 30, 5, 10, 4, 1)

    # category partition: report date is before the study started (error)
    def test_date_before_start(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "2027-01-01", 30, 5, 10, 4, 1)

    # category partition: a participant count is negative (error)
    def test_negative_count(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "2027-03-01", 30, -1, 10, 4, 1)

    # category partition: more serious events than events in total (error)
    def test_too_many_serious(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "2027-03-01", 30, 5, 10, 2, 3)


if __name__ == "__main__":
    unittest.main()
