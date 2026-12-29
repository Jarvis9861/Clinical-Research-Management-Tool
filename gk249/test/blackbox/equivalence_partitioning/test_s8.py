import unittest

from source.study_manager import StudyManager


# S8: search studies - one test for each TSL test frame (s8.tsl)
class TestSearchStudies(unittest.TestCase):

    # category partition: no filters (valid)
    def test_no_filters(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Diabetes Study", 3, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Asthma Follow Up", 3, "2027-01-10", "2027-06-01",
                        100)
        sm.studies[1]["status"] = "Recruiting"
        results = sm.search_studies(None, None, None)
        ids = []
        for study in results:
            ids.append(study["study_id"])
        self.assertEqual(["S001", "S002", "S003"], ids)

    # category partition: phase only (valid)
    def test_phase_only(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Diabetes Study", 3, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Asthma Follow Up", 3, "2027-01-10", "2027-06-01",
                        100)
        sm.studies[1]["status"] = "Recruiting"
        results = sm.search_studies(3, None, None)
        ids = []
        for study in results:
            ids.append(study["study_id"])
        self.assertEqual(["S002", "S003"], ids)

    # category partition: status only (valid)
    def test_status_only(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Diabetes Study", 3, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Asthma Follow Up", 3, "2027-01-10", "2027-06-01",
                        100)
        sm.studies[1]["status"] = "Recruiting"
        results = sm.search_studies(None, "Planning", None)
        ids = []
        for study in results:
            ids.append(study["study_id"])
        self.assertEqual(["S001", "S003"], ids)

    # category partition: keyword only (valid)
    def test_keyword_only(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Diabetes Study", 3, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Asthma Follow Up", 3, "2027-01-10", "2027-06-01",
                        100)
        sm.studies[1]["status"] = "Recruiting"
        results = sm.search_studies(None, None, "asthma")
        ids = []
        for study in results:
            ids.append(study["study_id"])
        self.assertEqual(["S001", "S003"], ids)

    # category partition: phase and status (valid)
    def test_phase_and_status(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Diabetes Study", 3, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Asthma Follow Up", 3, "2027-01-10", "2027-06-01",
                        100)
        sm.studies[1]["status"] = "Recruiting"
        results = sm.search_studies(3, "Planning", None)
        ids = []
        for study in results:
            ids.append(study["study_id"])
        self.assertEqual(["S003"], ids)

    # category partition: phase and keyword (valid)
    def test_phase_and_keyword(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Diabetes Study", 3, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Asthma Follow Up", 3, "2027-01-10", "2027-06-01",
                        100)
        sm.studies[1]["status"] = "Recruiting"
        results = sm.search_studies(3, None, "asthma")
        ids = []
        for study in results:
            ids.append(study["study_id"])
        self.assertEqual(["S003"], ids)

    # category partition: status and keyword (valid)
    def test_status_and_keyword(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Diabetes Study", 3, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Asthma Follow Up", 3, "2027-01-10", "2027-06-01",
                        100)
        sm.studies[1]["status"] = "Recruiting"
        results = sm.search_studies(None, "Planning", "ASTHMA")
        ids = []
        for study in results:
            ids.append(study["study_id"])
        self.assertEqual(["S001", "S003"], ids)

    # category partition: phase, status and keyword (valid)
    def test_phase_status_and_keyword(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Diabetes Study", 3, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Asthma Follow Up", 3, "2027-01-10", "2027-06-01",
                        100)
        sm.studies[1]["status"] = "Recruiting"
        results = sm.search_studies(3, "Planning", "asthma")
        ids = []
        for study in results:
            ids.append(study["study_id"])
        self.assertEqual(["S003"], ids)

    # category partition: phase below 1 (error)
    def test_phase_below_1(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Diabetes Study", 3, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Asthma Follow Up", 3, "2027-01-10", "2027-06-01",
                        100)
        sm.studies[1]["status"] = "Recruiting"
        with self.assertRaises(Exception):
            sm.search_studies(-2, None, None)

    # category partition: phase above 4 (error)
    def test_phase_above_4(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Diabetes Study", 3, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Asthma Follow Up", 3, "2027-01-10", "2027-06-01",
                        100)
        sm.studies[1]["status"] = "Recruiting"
        with self.assertRaises(Exception):
            sm.search_studies(9, None, None)

    # category partition: status not valid (error)
    def test_status_not_valid(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Diabetes Study", 3, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Asthma Follow Up", 3, "2027-01-10", "2027-06-01",
                        100)
        sm.studies[1]["status"] = "Recruiting"
        with self.assertRaises(Exception):
            sm.search_studies(None, "Finished", None)

    # category partition: keyword empty (error)
    def test_keyword_empty(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Diabetes Study", 3, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Asthma Follow Up", 3, "2027-01-10", "2027-06-01",
                        100)
        sm.studies[1]["status"] = "Recruiting"
        with self.assertRaises(Exception):
            sm.search_studies(None, None, "")

    # category partition: keyword over 50 characters (error)
    def test_keyword_over_50_characters(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Diabetes Study", 3, "2027-01-10", "2027-06-01", 100)
        sm.create_study("Asthma Follow Up", 3, "2027-01-10", "2027-06-01",
                        100)
        sm.studies[1]["status"] = "Recruiting"
        with self.assertRaises(Exception):
            sm.search_studies(None, None, "a" * 60)


if __name__ == "__main__":
    unittest.main()
