import unittest

from source.study_manager import StudyManager


# S5: add site - branch coverage, every if and loop in add_site gets run
# both ways (true and false)
#
# the branches in add_site:
# B1 study doesnt exist
# B2 study is closed or archived
# B3 the study has no sites list yet (so one gets made)
# B4 site name is empty
# B5 the loop checking names runs (or gets skipped when there are none)
# B6 another site already has that name
# B7 the study already has 10 sites
# B8 capacity is under 1 or over the target
# B9 the loop adding up capacity runs (or gets skipped)
# B10 total capacity would be more than twice the target
class TestAddSite(unittest.TestCase):

    # branch coverage: first site, so B3 is true, both loops are skipped and
    # every other if is false
    def test_first_site(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Leicester Royal", 50)
        self.assertEqual(1, len(sm.studies[0]["sites"]))

    # branch coverage: second site, so B3 is false, both loops run, B6 and B10
    # are false
    def test_second_site(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.add_site("S001", "Glenfield", 50)
        self.assertEqual(2, len(sm.studies[0]["sites"]))

    # branch coverage: B1 true - study doesnt exist
    def test_b1_not_found(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.add_site("S009", "Leicester Royal", 50)

    # branch coverage: B2 true - study is closed
    def test_b2_closed(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Closed"
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 50)

    # branch coverage: B4 true - site name is empty
    def test_b4_empty_name(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_site("S001", "", 50)

    # branch coverage: B6 true - same name already used (different capitals)
    def test_b6_duplicate(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Leicester Royal", 50)
        with self.assertRaises(Exception):
            sm.add_site("S001", "LEICESTER ROYAL", 50)

    # branch coverage: B7 true - already has 10 sites
    def test_b7_ten_sites(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        for i in range(10):
            sm.add_site("S001", "Site " + str(i), 1)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 50)

    # branch coverage: B8 true - capacity under 1 (left side of the or)
    def test_b8_capacity_low(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 0)

    # branch coverage: B8 true - capacity over the target (right side of the
    # or)
    def test_b8_capacity_high(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 101)

    # branch coverage: B10 true - total would go over twice the target
    def test_b10_total_too_big(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Site A", 100)
        sm.add_site("S001", "Site B", 100)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Site C", 1)


if __name__ == "__main__":
    unittest.main()
