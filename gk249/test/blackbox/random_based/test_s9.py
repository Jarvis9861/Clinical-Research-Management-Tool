import random
import unittest

from source.study_manager import StudyManager


# S9: study summary report - random inputs, checked against what the user
# story says
class TestStudySummaryReport(unittest.TestCase):

    # random based: 50 goes with random numbers of people (target is 100),
    # the label should match the percentage every time
    def test_random_recruitment_label(self):
        random.seed(9)
        for i in range(50):
            enrolled = random.randint(0, 60)
            withdrawn = random.randint(0, 30)
            completed = random.randint(0, 30)
            sm = StudyManager()
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            100)
            report = sm.study_summary_report("S001", "2027-03-01", enrolled,
                                             withdrawn, completed, 0, 0)
            total = enrolled + withdrawn + completed
            if total >= 100:
                expected = "Target met"
            elif total >= 75:
                expected = "On track"
            elif total >= 25:
                expected = "Behind"
            else:
                expected = "At risk"
            self.assertEqual(total, report["recruitment_percent"])
            self.assertEqual(expected, report["recruitment_label"])

    # random based: 50 goes with random event numbers, it should only fail
    # when there are more serious events than events overall
    def test_random_event_counts(self):
        random.seed(10)
        for i in range(50):
            events = random.randint(0, 5)
            serious = random.randint(0, 5)
            sm = StudyManager()
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            100)
            if serious <= events:
                report = sm.study_summary_report("S001", "2027-03-01", 10, 0,
                                                 0, events, serious)
                self.assertEqual(serious, report["serious_events"])
            else:
                with self.assertRaises(Exception):
                    sm.study_summary_report("S001", "2027-03-01", 10, 0, 0,
                                            events, serious)


if __name__ == "__main__":
    unittest.main()
