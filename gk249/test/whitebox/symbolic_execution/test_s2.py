import unittest

from source.study_manager import StudyManager


# S2: change study status - symbolic execution
# the inputs are treated as symbols (ID = study id, NS = new status,
# EC = enrolled count) and CS is the status the study is in now
#
# path 1: no study with ID                              -> error
# path 2: study found and NS isnt a real status          -> error
# path 3: ...NS real and CS == Archived                  -> error
# path 4: ...CS != Archived and NS == CS                 -> error
# path 5: ...NS != CS and NS isnt the next stage         -> error
# path 6: ...NS == Recruiting and no criteria            -> error
# path 7: ...NS == Recruiting, criteria, no arms         -> error
# path 8: ...NS == Recruiting, criteria, arms, no sites  -> error
# path 9: ...NS == Recruiting with everything set up     -> status changed
# path 10: ...NS == Active and EC < 1                    -> error
# path 11: ...NS == Active and EC >= 1                   -> status changed
# path 12: ...NS is Closed or Archived                   -> status changed
class TestChangeStudyStatus(unittest.TestCase):

    # symbolic execution: path 1 - no study with that ID
    def test_path_1(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Recruiting", 0)

    # symbolic execution: path 2 - NS isnt a real status
    def test_path_2(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Finished", 0)

    # symbolic execution: path 3 - CS is Archived
    def test_path_3(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Archived"
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Planning", 0)

    # symbolic execution: path 4 - NS is the same as CS
    def test_path_4(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Planning", 0)

    # symbolic execution: path 5 - NS skips ahead two stages
    def test_path_5(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Active", 5)

    # symbolic execution: path 6 - going to Recruiting with no criteria
    def test_path_6(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Recruiting", 0)

    # symbolic execution: path 7 - going to Recruiting with criteria but no
    # arms
    def test_path_7(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Recruiting", 0)

    # symbolic execution: path 8 - going to Recruiting with criteria and arms
    # but no sites
    def test_path_8(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Recruiting", 0)

    # symbolic execution: path 9 - going to Recruiting with everything set up
    def test_path_9(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        self.assertEqual("Recruiting", sm.studies[0]["status"])

    # symbolic execution: path 10 - going to Active with EC of 0
    def test_path_10(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        with self.assertRaises(Exception):
            sm.change_study_status("S001", "Active", 0)

    # symbolic execution: path 11 - going to Active with EC of 3
    def test_path_11(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 3)
        self.assertEqual("Active", sm.studies[0]["status"])

    # symbolic execution: path 12 - going from Active to Closed
    def test_path_12(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.set_eligibility_criteria("S001", 18, 65, "Any", [])
        sm.add_study_arm("S001", "Drug A", 1)
        sm.add_site("S001", "Leicester Royal", 50)
        sm.change_study_status("S001", "Recruiting", 0)
        sm.change_study_status("S001", "Active", 3)
        sm.change_study_status("S001", "Closed", 0)
        self.assertEqual("Closed", sm.studies[0]["status"])


if __name__ == "__main__":
    unittest.main()
