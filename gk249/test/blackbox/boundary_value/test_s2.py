import unittest

from source.study_manager import StudyManager


# S2: change study status - tests on and either side of each limit
class TestChangeStudyStatus(unittest.TestCase):

    # boundary value: enrolled 0 (error)
    def test_enrolled_0(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Active", 0)

    # boundary value: enrolled 1 (valid)
    def test_enrolled_1(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        self.assertEqual("Active", sm.studies[0]["status"])

    # boundary value: 1 arm and 1 site (valid)
    def test_1_arm_and_1_site(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        self.assertEqual("Recruiting", sm.studies[0]["status"])

    # boundary value: 0 arms (error)
    def test_0_arms(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_site("S001", "Leicester Royal", 50)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Recruiting", 0)

    # boundary value: 0 sites (error)
    def test_0_sites(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Recruiting", 0)

    # boundary value: move forward 1 stage (valid)
    def test_move_forward_1_stage(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        self.assertEqual("Recruiting", sm.studies[0]["status"])

    # boundary value: move forward 2 stages (error)
    def test_move_forward_2_stages(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Active", 1)

    # boundary value: move back 1 stage (error)
    def test_move_back_1_stage(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Planning", 0)

    # boundary value: last stage archived (valid)
    def test_last_stage_archived(self):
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

    # boundary value: change after archived (error)
    def test_change_after_archived(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        sm.change_study_status("S001", "Closed", 1)
        sm.change_study_status("S001", "Archived", 1)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Closed", 1)


if __name__ == "__main__":
    unittest.main()
