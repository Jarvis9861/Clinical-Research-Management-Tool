import unittest

from source.study_manager import StudyManager


# S9: study summary report - branch coverage, every if in
# study_summary_report gets run both ways (true and false)
#
# the branches in study_summary_report:
# B1 study doesnt exist
# B2 the date cant be read (the except part)
# B3 report date is before the start date
# B4 enrolled, withdrawn or completed is negative
# B5 adverse events or serious events is negative
# B6 more serious events than events overall
# B7 recruitment is 100% or more
# B8 recruitment is 75% or more
# B9 recruitment is 25% or more (otherwise its at risk)
class TestStudySummaryReport(unittest.TestCase):

    # branch coverage: B7 true - 100% recruited so target met
    def test_b7_target_met(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 100, 0, 0, 4, 1)
        self.assertEqual("Target met", report["recruitment_label"])

    # branch coverage: B7 false and B8 true - 75% so on track
    def test_b8_on_track(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 75, 0, 0, 4, 1)
        self.assertEqual("On track", report["recruitment_label"])

    # branch coverage: B8 false and B9 true - 45% so behind
    def test_b9_behind(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 30, 5, 10, 4, 1)
        self.assertEqual("Behind", report["recruitment_label"])

    # branch coverage: B9 false - 24% so at risk
    def test_b9_false_at_risk(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        report = sm.study_summary_report("S001", "2027-03-01", 24, 0, 0, 4, 1)
        self.assertEqual("At risk", report["recruitment_label"])

    # branch coverage: B1 true - study doesnt exist
    def test_b1_not_found(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S009", "2027-03-01", 30, 5, 10, 4, 1)

    # branch coverage: B2 true - date cant be read so the except runs
    def test_b2_bad_date(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "01/03/2027", 30, 5, 10, 4, 1)

    # branch coverage: B3 true - report date is before the start
    def test_b3_before_start(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "2027-01-09", 30, 5, 10, 4, 1)

    # branch coverage: B4 true - enrolled is negative
    def test_b4_enrolled_negative(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "2027-03-01", -1, 5, 10, 4, 1)

    # branch coverage: B4 true - withdrawn is negative
    def test_b4_withdrawn_negative(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "2027-03-01", 30, -1, 10, 4, 1)

    # branch coverage: B4 true - completed is negative
    def test_b4_completed_negative(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "2027-03-01", 30, 5, -1, 4, 1)

    # branch coverage: B5 true - adverse events is negative
    def test_b5_events_negative(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "2027-03-01", 30, 5, 10, -1, 0)

    # branch coverage: B5 true - serious events is negative
    def test_b5_serious_negative(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "2027-03-01", 30, 5, 10, 4, -1)

    # branch coverage: B6 true - more serious events than events
    def test_b6_too_many_serious(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.study_summary_report("S001", "2027-03-01", 30, 5, 10, 2, 3)


if __name__ == "__main__":
    unittest.main()
