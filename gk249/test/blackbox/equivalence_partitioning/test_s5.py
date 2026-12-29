import unittest

from source.study_manager import StudyManager


# S5: add site - one test for each TSL test frame (s5.tsl)
class TestAddSite(unittest.TestCase):

    # category partition: study planning (valid)
    def test_study_planning(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Leicester Royal", 50)
        self.assertEqual("Leicester Royal", sm.studies[0]["sites"][0]["name"])
        self.assertEqual(50, sm.studies[0]["sites"][0]["capacity"])

    # category partition: study recruiting (valid)
    def test_study_recruiting(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Recruiting"
        sm.add_site("S001", "Leicester Royal", 50)
        self.assertEqual("Leicester Royal", sm.studies[0]["sites"][0]["name"])
        self.assertEqual(50, sm.studies[0]["sites"][0]["capacity"])

    # category partition: study active (valid)
    def test_study_active(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        sm.add_site("S001", "Leicester Royal", 50)
        self.assertEqual("Leicester Royal", sm.studies[0]["sites"][0]["name"])
        self.assertEqual(50, sm.studies[0]["sites"][0]["capacity"])

    # category partition: study not found (error)
    def test_study_not_found(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_site("S999", "Leicester Royal", 50)

    # category partition: study closed (error)
    def test_study_closed(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Closed"
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 50)

    # category partition: site name empty (error)
    def test_site_name_empty(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_site("S001", "", 50)

    # category partition: site name same as existing site (error)
    def test_site_name_same_as_existing_site(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Leicester Royal", 50)
        with self.assertRaises(Exception):
            sm.add_site("S001", "leicester royal", 20)
        self.assertEqual(1, len(sm.studies[0]["sites"]))

    # category partition: capacity below 1 (error)
    def test_capacity_below_1(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", -5)

    # category partition: capacity above target (error)
    def test_capacity_above_target(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 150)

    # category partition: already 10 sites (error)
    def test_already_10_sites(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        for number in range(10):
            sm.add_site("S001", "Site " + str(number), 1)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Glenfield", 1)
        self.assertEqual(10, len(sm.studies[0]["sites"]))

    # category partition: total capacity over twice target (error)
    def test_total_capacity_over_twice_target(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Leicester Royal", 100)
        sm.add_site("S001", "Glenfield", 90)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester General", 50)
        self.assertEqual(2, len(sm.studies[0]["sites"]))


if __name__ == "__main__":
    unittest.main()
