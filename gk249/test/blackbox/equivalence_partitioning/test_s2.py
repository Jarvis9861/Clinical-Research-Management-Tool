import unittest

from source.study_manager import StudyManager


# S2: change study status - one test for each TSL test frame (s2.tsl)
class TestChangeStudyStatus(unittest.TestCase):

    def test_planning_to_recruiting(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        self.assertEqual("Recruiting", sm.studies[0]["status"])

    def test_recruiting_to_active(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        self.assertEqual("Active", sm.studies[0]["status"])

    def test_active_to_closed(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        sm.change_study_status("S001", "Closed", 1)
        self.assertEqual("Closed", sm.studies[0]["status"])

    def test_closed_to_archived(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        sm.change_study_status("S001", "Closed", 1)
        sm.change_study_status("S001", "Archived", 1)
        self.assertEqual("Archived", sm.studies[0]["status"])

    def test_study_not_found(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        with self.assertRaises(Exception):
            sm.change_study_status("S999", "Recruiting", 0)

    def test_current_status_archived(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.studies[0]["status"] = "Archived"
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Planning", 0)
        self.assertEqual("Archived", sm.studies[0]["status"])

    def test_new_status_same_as_current(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Planning", 0)

    def test_new_status_skips_a_stage(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Active", 1)
        self.assertEqual("Planning", sm.studies[0]["status"])

    def test_new_status_goes_back(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Planning", 0)
        self.assertEqual("Recruiting", sm.studies[0]["status"])

    def test_new_status_does_not_exist(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Finished", 0)

    def test_criteria_missing(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Recruiting", 0)
        self.assertEqual("Planning", sm.studies[0]["status"])

    def test_no_arms(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_site("S001", "Leicester Royal", 50)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Recruiting", 0)
        self.assertEqual("Planning", sm.studies[0]["status"])

    def test_no_sites(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Recruiting", 0)
        self.assertEqual("Planning", sm.studies[0]["status"])

    def test_no_enrolled_participants(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Active", 0)
        self.assertEqual("Recruiting", sm.studies[0]["status"])


if __name__ == "__main__":
    unittest.main()
