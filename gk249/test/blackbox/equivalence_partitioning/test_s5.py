import unittest

from source.study_manager import StudyManager


# S5: add site - one test for each TSL test frame (s5.tsl)
class TestAddSite(unittest.TestCase):

    def test_study_planning(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Leicester Royal", 50)
        self.assertEqual("Leicester Royal", sm.studies[0]["sites"][0]["name"])
        self.assertEqual(50, sm.studies[0]["sites"][0]["capacity"])

    def test_study_recruiting(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Recruiting"
        sm.add_site("S001", "Leicester Royal", 50)
        self.assertEqual("Leicester Royal", sm.studies[0]["sites"][0]["name"])
        self.assertEqual(50, sm.studies[0]["sites"][0]["capacity"])

    def test_study_active(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        sm.add_site("S001", "Leicester Royal", 50)
        self.assertEqual("Leicester Royal", sm.studies[0]["sites"][0]["name"])
        self.assertEqual(50, sm.studies[0]["sites"][0]["capacity"])

    def test_study_not_found(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_site("S999", "Leicester Royal", 50)

    def test_study_closed(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Closed"
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 50)

    def test_site_name_empty(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_site("S001", "", 50)

    def test_site_name_same_as_existing_site(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Leicester Royal", 50)
        with self.assertRaises(Exception):
            sm.add_site("S001", "leicester royal", 20)
        self.assertEqual(1, len(sm.studies[0]["sites"]))

    def test_capacity_below_1(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", -5)

    def test_capacity_above_target(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 150)

    def test_already_10_sites(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        for number in range(10):
            sm.add_site("S001", "Site " + str(number), 1)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Glenfield", 1)
        self.assertEqual(10, len(sm.studies[0]["sites"]))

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
