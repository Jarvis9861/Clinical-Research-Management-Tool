import unittest

from source.study_manager import StudyManager


# S8: search studies - branch coverage, every if and loop in search_studies
# gets run both ways (true and false)
#
# the branches in search_studies:
# B1 a phase is given and its under 1 or over 4
# B2 a status is given and it isnt real
# B3 a keyword is given
# B4 the keyword is empty
# B5 the keyword is over 50 characters
# B6 the loop over studies runs (or gets skipped when there are none)
# B7 a phase is given and the study is a different phase
# B8 a status is given and the study has a different status
# B9 a keyword is given (inside the loop)
# B10 the keyword isnt in the study title
class TestSearchStudies(unittest.TestCase):

    # branch coverage: no filters and no studies, so the loop is skipped
    def test_no_studies(self):
        sm = StudyManager()
        results = sm.search_studies(None, None, None)
        self.assertEqual([], results)

    # branch coverage: no filters so B7, B8 and B9 are false and both studies
    # come back
    def test_no_filters(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Diabetes Study", 3, "2027-01-10", "2027-06-01", 100)
        results = sm.search_studies(None, None, None)
        self.assertEqual(2, len(results))

    # branch coverage: B7 true for one study and false for the other
    def test_b7_phase_filter(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Diabetes Study", 3, "2027-01-10", "2027-06-01", 100)
        results = sm.search_studies(3, None, None)
        self.assertEqual("Diabetes Study", results[0]["title"])
        self.assertEqual(1, len(results))

    # branch coverage: B8 true for one study and false for the other
    def test_b8_status_filter(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Diabetes Study", 3, "2027-01-10", "2027-06-01", 100)
        sm.studies[1]["status"] = "Recruiting"
        results = sm.search_studies(None, "Recruiting", None)
        self.assertEqual(1, len(results))

    # branch coverage: B9 true and B10 true for one study and false for the
    # other
    def test_b10_keyword_filter(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Diabetes Study", 3, "2027-01-10", "2027-06-01", 100)
        results = sm.search_studies(None, None, "asthma")
        self.assertEqual("Asthma Trial", results[0]["title"])
        self.assertEqual(1, len(results))

    # branch coverage: B1 true - phase under 1 (left side of the or)
    def test_b1_phase_low(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.search_studies(0, None, None)

    # branch coverage: B1 true - phase over 4 (right side of the or)
    def test_b1_phase_high(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.search_studies(5, None, None)

    # branch coverage: B2 true - status isnt real
    def test_b2_bad_status(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.search_studies(None, "Paused", None)

    # branch coverage: B4 true - keyword is empty
    def test_b4_empty_keyword(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.search_studies(None, None, "")

    # branch coverage: B5 true - keyword is 51 characters
    def test_b5_long_keyword(self):
        sm = StudyManager()
        keyword = "a" * 51
        with self.assertRaises(Exception):
            sm.search_studies(None, None, keyword)


if __name__ == "__main__":
    unittest.main()
