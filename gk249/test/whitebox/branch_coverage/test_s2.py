import unittest

from source.study_manager import StudyManager


# S2: change study status - branch coverage, every if in
# change_study_status gets run both ways (true and false)
#
# the branches in change_study_status:
# B1 study doesnt exist
# B2 new status isnt a real status
# B3 study is already archived
# B4 new status is the same as the current one
# B5 its not the next stage along
# B6 moving to recruiting
# B7 criteria havent been set
# B8 there are no arms (not in the study, or an empty list)
# B9 there are no sites (not in the study, or an empty list)
# B10 moving to active with nobody enrolled
class TestChangeStudyStatus(unittest.TestCase):

    # branch coverage: B6 true and B7, B8, B9 false - planning to recruiting
    # with everything set up
    def test_b6_to_recruiting(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        self.assertEqual("Recruiting", sm.studies[0]["status"])

    # branch coverage: B6 false and B10 false - recruiting to active with 1
    # enrolled
    def test_b10_false_to_active(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        self.assertEqual("Active", sm.studies[0]["status"])

    # branch coverage: B6 false and B10 left side false - active to closed
    def test_b10_not_active(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 1)
        sm.change_study_status("S001", "Closed", 0)
        self.assertEqual("Closed", sm.studies[0]["status"])

    # branch coverage: B1 true - study doesnt exist
    def test_b1_not_found(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.change_study_status("S009", "Recruiting", 0)

    # branch coverage: B2 true - status isnt real
    def test_b2_bad_status(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Paused", 0)

    # branch coverage: B3 true - study is archived
    def test_b3_archived(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Archived"
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Closed", 0)

    # branch coverage: B4 true - already has that status
    def test_b4_same_status(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Planning", 0)

    # branch coverage: B5 true - tries to skip a stage
    def test_b5_skip_stage(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Active", 1)

    # branch coverage: B7 true - no criteria set
    def test_b7_no_criteria(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Recruiting", 0)

    # branch coverage: B8 true - no arms key in the study
    def test_b8_no_arms(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Recruiting", 0)

    # branch coverage: B8 true - arms list is there but empty
    def test_b8_empty_arms(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.studies[0]["arms"] = []
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Recruiting", 0)

    # branch coverage: B9 true - no sites key in the study
    def test_b9_no_sites(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Recruiting", 0)

    # branch coverage: B9 true - sites list is there but empty
    def test_b9_empty_sites(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.studies[0]["sites"] = []
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Recruiting", 0)

    # branch coverage: B10 true - moving to active with nobody enrolled
    def test_b10_nobody_enrolled(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Active", 0)


if __name__ == "__main__":
    unittest.main()
