import unittest

from source.study_manager import StudyManager


# S8: search studies - symbolic execution
# filters checked first, then any study that doesnt match is skipped.
# loop 0 or 1 times
#
# path 1: the phase isnt 1 to 4 -> error
# path 2: the status isnt a real one -> error
# path 3: the keyword is empty -> error
# path 4: the keword is over 50 characters -> error
# path 5: filters fine but there are no studies -> nothing found
# path 6: the 1 study is a different phase -> nothing found
# path 7: phase maches but the status is different -> nothing found
# path 8: phase and status match but the keyword isnt in the title
#         -> nothing found
# path 9: phase, status and keyword all match -> study found
# path 10: no filters at all -> study found
class TestSearchStudies(unittest.TestCase):

    # symbolic execution: path 1 - phase 9
    def test_path_1(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.search_studies(9, None, None)

    # symbolic execution: path 2 - status Open (not a real one)
    def test_path_2(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.search_studies(None, "Open", None)

    # symbolic execution: path 3 - keyword is empty
    def test_path_3(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.search_studies(None, None, "")

    # symbolic execution: path 4 - keyword is 60 characters
    def test_path_4(self):
        sm = StudyManager()
        keyword = "a" * 60
        with self.assertRaises(Exception):
            sm.search_studies(None, None, keyword)

    # symbolic execution: path 5 - no studies at all
    def test_path_5(self):
        sm = StudyManager()
        results = sm.search_studies(2, None, None)
        self.assertEqual([], results)

    # symbolic execution: path 6 - study is phase 2 but searching phase 3
    def test_path_6(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        results = sm.search_studies(3, None, None)
        self.assertEqual([], results)

    # symbolic execution: path 7 - study is Planning but searching Active
    def test_path_7(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        results = sm.search_studies(2, "Active", None)
        self.assertEqual([], results)

    # symbolic execution: path 8 - searching cancer but the title is Asthma
    # Trial
    def test_path_8(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        results = sm.search_studies(2, "Planning", "cancer")
        self.assertEqual([], results)

    # symbolic execution: path 9 - phase, status and keyword all match
    def test_path_9(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        results = sm.search_studies(2, "Planning", "trial")
        self.assertEqual("S001", results[0]["study_id"])

    # symbolic execution: path 10 - no filters so the study comes back
    def test_path_10(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        results = sm.search_studies(None, None, None)
        self.assertEqual(1, len(results))


if __name__ == "__main__":
    unittest.main()
