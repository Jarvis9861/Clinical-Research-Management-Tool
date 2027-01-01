import unittest

from source.study_manager import StudyManager


# S6: assign staff - branch coverage, every if and loop in assign_staff
# gets run both ways (true and false)
#
# the branches in assign_staff:
# B1 study doesnt exist
# B2 study is closed or archived
# B3 role isnt PI, Coordinator, Nurse or Pharmacist
# B4 staff name is empty
# B5 the study has no staff list yet (so one gets made)
# B6 the loop over staff runs (or gets skipped when there are none)
# B7 that person already has a role
# B8 the member being counted is a PI
# B9 the member being counted is a coordinator
# B10 the member being counted is a nurse
# B11 adding a PI when there already is one
# B12 adding a coordinator when there are already 2
# B13 adding a nurse when there are already 5
# B14 adding a pharmacist when there is no PI
class TestAssignStaff(unittest.TestCase):

    # branch coverage: first member, so B5 is true, the loop is skipped and the
    # role checks are false
    def test_first_member(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Dr Patel", "PI")
        self.assertEqual(1, len(sm.studies[0]["staff"]))

    # branch coverage: loop runs over one of each role so B8, B9 and B10 are
    # all true once, and the last member is a pharmacist so none of B8 to B10
    # match them
    def test_loop_counts_each_role(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Dr Patel", "PI")
        sm.assign_staff("S001", "Sam Lee", "Coordinator")
        sm.assign_staff("S001", "Jo King", "Nurse")
        sm.assign_staff("S001", "Ali Khan", "Pharmacist")
        sm.assign_staff("S001", "Amy Fox", "Nurse")
        self.assertEqual(5, len(sm.studies[0]["staff"]))

    # branch coverage: B14 false - pharmacist added once theres a PI
    def test_b14_pharmacist_with_pi(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Dr Patel", "PI")
        sm.assign_staff("S001", "Ali Khan", "Pharmacist")
        self.assertEqual("Pharmacist", sm.studies[0]["staff"][1]["role"])

    # branch coverage: B1 true - study doesnt exist
    def test_b1_not_found(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.assign_staff("S009", "Dr Patel", "PI")

    # branch coverage: B2 true - study is archived
    def test_b2_archived(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Archived"
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Dr Patel", "PI")

    # branch coverage: B3 true - role isnt real
    def test_b3_bad_role(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Dr Patel", "Doctor")

    # branch coverage: B4 true - staff name is empty
    def test_b4_empty_name(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "", "Nurse")

    # branch coverage: B7 true - same person already has a role (different
    # capitals)
    def test_b7_duplicate_person(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Jo King", "Nurse")
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "JO KING", "Coordinator")

    # branch coverage: B11 true - already has a PI
    def test_b11_second_pi(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Dr Patel", "PI")
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Dr Shah", "PI")

    # branch coverage: B12 true - already has 2 coordinators
    def test_b12_third_coordinator(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Sam Lee", "Coordinator")
        sm.assign_staff("S001", "Mo Ali", "Coordinator")
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Tom Hill", "Coordinator")

    # branch coverage: B13 true - already has 5 nurses
    def test_b13_sixth_nurse(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        for i in range(5):
            sm.assign_staff("S001", "Nurse " + str(i), "Nurse")
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Jo King", "Nurse")

    # branch coverage: B14 true - pharmacist with no PI
    def test_b14_pharmacist_no_pi(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Ali Khan", "Pharmacist")


if __name__ == "__main__":
    unittest.main()
