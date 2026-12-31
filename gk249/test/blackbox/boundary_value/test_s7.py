import unittest

from source.study_manager import StudyManager


# S7: close study - tests right on and either side of each limit
class TestCloseStudy(unittest.TestCase):

    # boundary value: 0 participants, just under the limit (error)
    def test_0_participants(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 0, 0, 0, 0, 0)
        self.assertEqual("Active", sm.studies[0]["status"])

    # boundary value: 1 participant is the least you need (valid)
    def test_1_participant(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        sm.close_study("S001", "2027-05-01", 1, 0, 0, 0, 0)
        self.assertEqual("Closed", sm.studies[0]["status"])

    # boundary value: closing the day before it started (error)
    def test_day_before_start(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-01-09", 10, 0, 0, 0, 0)
        self.assertEqual("Active", sm.studies[0]["status"])

    # boundary value: closing on the same day it started (valid)
    def test_on_start_date(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        sm.close_study("S001", "2027-01-10", 10, 0, 0, 0, 0)
        self.assertEqual("Closed", sm.studies[0]["status"])

    # boundary value: just 1 person still enrolled is enough to stop it (error)
    def test_1_enrolled(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 10, 1, 0, 0, 0)

    # boundary value: just 1 visit still booked (error)
    def test_1_visit(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 10, 0, 1, 0, 0)

    # boundary value: just 1 adverse event still open (error)
    def test_1_adverse_event(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 10, 0, 0, 1, 0)

    # boundary value: just 1 data query still open (error)
    def test_1_data_query(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 10, 0, 0, 0, 1)


if __name__ == "__main__":
    unittest.main()
