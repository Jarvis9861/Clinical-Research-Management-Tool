import unittest

from source.study_manager import StudyManager


# S5: add site - symbolic execution
# the inputs are treated as symbols (NAME = site name, CAP = capacity),
# TGT is the study's target and SITES is the list of sites already there.
# the loops over SITES are limited to 0 or 1 times round, apart from
# path 5 which needs 10 sites there already.
#
# path 1: no study with that id                           -> error
# path 2: study is Closed or Archived                     -> error
# path 3: ...NAME == ""                                   -> error
# path 4: ...len(SITES) == 1 and it has the same name     -> error
# path 5: ...no clash and len(SITES) >= 10                -> error
# path 6: ...CAP < 1 or CAP > TGT                         -> error
# path 7: ...CAP + the other capacities > TGT * 2         -> error
#         (this one needs 2 sites there already)
# path 8: ...all fine and SITES was empty                 -> site added
# path 9: ...all fine and SITES had 1 different site      -> site added
class TestAddSite(unittest.TestCase):

    # symbolic execution: path 1 - no study with that id
    def test_path_1(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 50)

    # symbolic execution: path 2 - study is Archived
    def test_path_2(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Archived"
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 50)

    # symbolic execution: path 3 - NAME is empty
    def test_path_3(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_site("S001", "", 50)

    # symbolic execution: path 4 - NAME matches the site thats there
    def test_path_4(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Leicester Royal", 50)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 50)

    # symbolic execution: path 5 - SITES already has 10
    def test_path_5(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        for i in range(10):
            sm.add_site("S001", "Site " + str(i), 5)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 50)

    # symbolic execution: path 6 - CAP is 500 with a TGT of 100
    def test_path_6(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 500)

    # symbolic execution: path 7 - 200 already there so CAP of 1 goes over 200
    def test_path_7(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Glenfield", 100)
        sm.add_site("S001", "Royal Infirmary", 100)
        with self.assertRaises(Exception):
            sm.add_site("S001", "Leicester Royal", 1)

    # symbolic execution: path 8 - first site added
    def test_path_8(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Leicester Royal", 50)
        self.assertEqual([{"name": "Leicester Royal", "capacity": 50}],
                         sm.studies[0]["sites"])

    # symbolic execution: path 9 - second site added next to a different one
    def test_path_9(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.add_site("S001", "Glenfield", 30)
        self.assertEqual(2, len(sm.studies[0]["sites"]))


if __name__ == "__main__":
    unittest.main()
