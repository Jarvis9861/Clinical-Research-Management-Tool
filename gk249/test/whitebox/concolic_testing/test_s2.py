import unittest

from source.study_manager import StudyManager


# S2: change study status - concolic testing
# start with a normal input, then flip one check at a time
#
# run 1: set up study, Planning to Recruiting -> changed
# run 2: no sites -> error
# run 3: no arms -> error
# run 4: no criteria -> error
# run 5: Recruiting to Active with 0 enrolled -> error
# run 6: Recruiting to Active with 2 enrolled -> changed
# run 7: Active to Closed -> changed
# run 8: Planning straight to Active -> error
# run 9: Planning to Planning -> error
# run 10: archived study -> error
# run 11: status "Done" -> error
# run 12: study S009 -> error


class TestChangeStudyStatus(unittest.TestCase):

    # concolic testing: run 1 - set up study goes to Recruiting
    def test_run_1(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        self.assertEqual("Recruiting", sm.studies[0]["status"])

    # concolic testing: run 2 - sites flipped to none
    def test_run_2(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Recruiting", 0)

    # concolic testing: run 3 - arms flipped to none
    def test_run_3(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Recruiting", 0)

    # concolic testing: run 4 - criteria flipped to none
    def test_run_4(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Recruiting", 0)

    # concolic testing: run 5 - moving to Active with 0 enrolled
    def test_run_5(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Active", 0)

    # concolic testing: run 6 - enrolled flipped to 2
    def test_run_6(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 2)
        self.assertEqual("Active", sm.studies[0]["status"])

    # concolic testing: run 7 - active check flipped, moving to Closed
    def test_run_7(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 2)
        sm.change_study_status("S001", "Closed", 0)
        self.assertEqual("Closed", sm.studies[0]["status"])

    # concolic testing: run 8 - next stage flipped, Planning to Active
    def test_run_8(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Active", 2)

    # concolic testing: run 9 - same status flipped, Planning to Planning
    def test_run_9(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Planning", 0)

    # concolic testing: run 10 - archived flipped
    def test_run_10(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Archived"
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Closed", 0)

    # concolic testing: run 11 - real status flipped to Done
    def test_run_11(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Done", 0)

    # concolic testing: run 12 - study found flipped to S009
    def test_run_12(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.change_study_status("S009", "Recruiting", 0)


if __name__ == "__main__":
    unittest.main()
