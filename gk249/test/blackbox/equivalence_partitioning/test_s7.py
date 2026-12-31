import unittest

from source.study_manager import StudyManager


# S7: close study - one test for each frame in s7.tsl
class TestCloseStudy(unittest.TestCase):

    # category partition: nothing left open so it closes (valid)
    def test_nothing_open(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        sm.close_study("S001", "2027-05-01", 10, 0, 0, 0, 0)
        self.assertEqual("Closed", sm.studies[0]["status"])

    # category partition: study id doesnt exist (error)
    def test_study_not_found(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        with self.assertRaises(Exception):
            sm.close_study("S002", "2027-05-01", 10, 0, 0, 0, 0)
        self.assertEqual("Active", sm.studies[0]["status"])

    # category partition: study is still in planning, not active (error)
    def test_study_not_active(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 10, 0, 0, 0, 0)
        self.assertEqual("Planning", sm.studies[0]["status"])

    # category partition: nobody ever joined the study (error)
    def test_no_participants(self):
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

    # category partition: closing date is before the study started (error)
    def test_date_before_start(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-01-01", 10, 0, 0, 0, 0)
        self.assertEqual("Active", sm.studies[0]["status"])

    # category partition: closing date not written as YYYY-MM-DD (error)
    def test_date_wrong_format(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        with self.assertRaises(Exception):
            sm.close_study("S001", "01/05/2027", 10, 0, 0, 0, 0)
        self.assertEqual("Active", sm.studies[0]["status"])

    # category partition: someone is still enrolled (error)
    def test_participant_enrolled(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 10, 1, 0, 0, 0)
        self.assertEqual("Active", sm.studies[0]["status"])

    # category partition: there are visits still booked in (error)
    def test_visit_scheduled(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 10, 0, 2, 0, 0)
        self.assertEqual("Active", sm.studies[0]["status"])

    # category partition: an adverse event is still open (error)
    def test_adverse_event_open(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 10, 0, 0, 1, 0)
        self.assertEqual("Active", sm.studies[0]["status"])

    # category partition: a data query is still open (error)
    def test_data_query_open(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        with self.assertRaises(Exception):
            sm.close_study("S001", "2027-05-01", 10, 0, 0, 0, 3)
        self.assertEqual("Active", sm.studies[0]["status"])


if __name__ == "__main__":
    unittest.main()
