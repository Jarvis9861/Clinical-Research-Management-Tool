import unittest

from source.study_manager import StudyManager


# S7: close study - branch coverage, every if in close_study gets run both
# ways (true and false)
#
# the branches in close_study:
# B1 study doesnt exist
# B2 study isnt active
# B3 the study has no participants
# B4 the closing date cant be read (the except part)
# B5 closing date is before the start date
# B6 someone is still enrolled
# B7 a visit is still scheduled
# B8 an adverse event is still open
# B9 a data query is still open
class TestCloseStudy(unittest.TestCase):

    # branch coverage: every if is false so the study closes
    def test_all_false(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        sm.close_study("S001", "2027-05-01", 10, 0, 0, 0, 0)
        self.assertEqual("Closed", sm.studies[0]["status"])

    # branch coverage: B1 true - study doesnt exist
    def test_b1_not_found(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        with self.assertRaises(Exception):
            sm.close_study("S009", "2027-05-01", 10, 0, 0, 0, 0)

    # branch coverage: B2 true - study is still in planning
    def test_b2_not_active(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 10, 0, 0, 0, 0)

    # branch coverage: B3 true - no participants
    def test_b3_no_participants(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 0, 0, 0, 0, 0)

    # branch coverage: B4 true - date cant be read so the except runs
    def test_b4_bad_date(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        with self.assertRaises(Exception):
            sm.close_study("S001", "01/05/2027", 10, 0, 0, 0, 0)

    # branch coverage: B5 true - closing date is before the start
    def test_b5_before_start(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-01-09", 10, 0, 0, 0, 0)

    # branch coverage: B6 true - someone still enrolled
    def test_b6_enrolled(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 10, 1, 0, 0, 0)

    # branch coverage: B7 true - a visit still scheduled
    def test_b7_visit(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 10, 0, 1, 0, 0)

    # branch coverage: B8 true - an adverse event still open
    def test_b8_event(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 10, 0, 0, 1, 0)

    # branch coverage: B9 true - a data query still open
    def test_b9_query(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 10, 0, 0, 0, 1)


if __name__ == "__main__":
    unittest.main()
