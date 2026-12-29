import unittest

from source.study_manager import StudyManager


# S5: add site - tests on and either side of each limit
class TestAddSite(unittest.TestCase):

    # boundary value: capacity 0 (error)
    def test_capacity_0(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 0)

    # boundary value: capacity 1 (valid)
    def test_capacity_1(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Leicester Royal", 1)
        self.assertEqual(1, sm.studies[0]["sites"][0]["capacity"])

    # boundary value: capacity equal to target (valid)
    def test_capacity_equal_to_target(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Leicester Royal", 100)
        self.assertEqual(100, sm.studies[0]["sites"][0]["capacity"])

    # boundary value: capacity one above target (error)
    def test_capacity_one_above_target(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 101)

    # boundary value: tenth site (valid)
    def test_tenth_site(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        for number in range(9):
            sm.add_site("S001", "Site " + str(number), 1)
        sm.add_site("S001", "Glenfield", 1)
        self.assertEqual(10, len(sm.studies[0]["sites"]))

    # boundary value: eleventh site (error)
    def test_eleventh_site(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        for number in range(10):
            sm.add_site("S001", "Site " + str(number), 1)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Glenfield", 1)

    # boundary value: total capacity equal to twice target (valid)
    def test_total_capacity_equal_to_twice_target(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Leicester Royal", 100)
        sm.add_site("S001", "Glenfield", 100)
        self.assertEqual(2, len(sm.studies[0]["sites"]))

    # boundary value: total capacity one over twice target (error)
    def test_total_capacity_one_over_twice_target(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Leicester Royal", 100)
        sm.add_site("S001", "Glenfield", 100)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester General", 1)


if __name__ == "__main__":
    unittest.main()
