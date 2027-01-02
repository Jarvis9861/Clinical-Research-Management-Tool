import unittest

from source.study_manager import StudyManager


# S7: close study - symbolic execution
# checks go in order and it stops at the first problem, no loops
#
# path 1: the study id doesnt exist -> error
# path 2: the study isnt active -> error
# path 3: nobody ever joined the study -> error
# path 4: the closing date isnt written like 2027-05-01 -> error
# path 5: the closing date is before the study started -> error
# path 6: someone is still enrolled -> error
# path 7: a visit is still booked in -> error
# path 8: an adverse event is still open -> error
# path 9: a data query is still open -> error
# path 10: nothing left open -> study closed
class TestCloseStudy(unittest.TestCase):

    # symbolic execution: path 1 - no study with that id
    def test_path_1(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 10, 0, 0, 0, 0)

    # symbolic execution: path 2 - study is still recruiting
    def test_path_2(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Recruiting"
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 10, 0, 0, 0, 0)

    # symbolic execution: path 3 - 0 participants
    def test_path_3(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 0, 0, 0, 0, 0)

    # symbolic execution: path 4 - date written as May 2027
    def test_path_4(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        with self.assertRaises(Exception):
            sm.close_study("S001", "May 2027", 10, 0, 0, 0, 0)

    # symbolic execution: path 5 - date is a year before the start
    def test_path_5(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        with self.assertRaises(Exception):
            sm.close_study("S001", "2026-01-10", 10, 0, 0, 0, 0)

    # symbolic execution: path 6 - 4 still enrolled
    def test_path_6(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 10, 4, 0, 0, 0)

    # symbolic execution: path 7 - 2 visits still booked
    def test_path_7(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 10, 0, 2, 0, 0)

    # symbolic execution: path 8 - 3 adverse events open
    def test_path_8(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 10, 0, 0, 3, 0)

    # symbolic execution: path 9 - 5 data queries open
    def test_path_9(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 10, 0, 0, 0, 5)

    # symbolic execution: path 10 - nothing left open
    def test_path_10(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Active"
        sm.close_study("S001", "2027-05-01", 10, 0, 0, 0, 0)
        self.assertEqual("Closed", sm.studies[0]["status"])
        self.assertEqual("2027-05-01", sm.studies[0]["closed_date"])


if __name__ == "__main__":
    unittest.main()
