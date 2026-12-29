import unittest

from source.study_manager import StudyManager


# S8: search studies - tests on and either side of each limit
class TestSearchStudies(unittest.TestCase):

    # boundary value: phase 0 (error)
    def test_phase_0(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.search_studies(0, None, None)

    # boundary value: phase 1 (valid)
    def test_phase_1(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        results = sm.search_studies(1, None, None)
        self.assertEqual(0, len(results))

    # boundary value: phase 4 (valid)
    def test_phase_4(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        results = sm.search_studies(4, None, None)
        self.assertEqual(0, len(results))

    # boundary value: phase 5 (error)
    def test_phase_5(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.search_studies(5, None, None)

    # boundary value: keyword 1 character (valid)
    def test_keyword_1_character(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        results = sm.search_studies(None, None, "a")
        self.assertEqual(1, len(results))

    # boundary value: keyword 50 characters (valid)
    def test_keyword_50_characters(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        results = sm.search_studies(None, None, "a" * 50)
        self.assertEqual(0, len(results))

    # boundary value: keyword 51 characters (error)
    def test_keyword_51_characters(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.search_studies(None, None, "a" * 51)

    # boundary value: no studies at all (valid)
    def test_no_studies(self):
        sm = StudyManager()
        results = sm.search_studies(None, None, None)
        self.assertEqual(0, len(results))


if __name__ == "__main__":
    unittest.main()
