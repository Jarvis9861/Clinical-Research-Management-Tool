import unittest

from source.study_manager import StudyManager


# S6: assign staff - symbolic execution
# checks go in order and it stops at the first problem. loops 0 or 1 times
# (paths 7 and 8 need more staff there first)
#
# path 1: the study id doesnt exist -> error
# path 2: the study is closed or archived -> error
# path 3: the role isnt PI, Coordinator, Nurse or Pharmacist -> error
# path 4: the name is empty -> error
# path 5: that person is already on the study -> error
# path 6: adding a PI when theres already one -> error
# path 7: adding a coordinator when theres already 2 -> error
# path 8: adding a nurse when theres already 5 -> error
# path 9: adding a pharmacist when theres no PI -> error
# path 10: all fine, first person added is a PI -> added
# path 11: all fine, pharmacist added after a PI -> added
# path 12: all fine, coordinator added after a nurse -> added
# path 13: all fine, nurse added after a coordinator -> added
class TestAssignStaff(unittest.TestCase):

    # symbolic execution: path 1 - no study with that id
    def test_path_1(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Dr Patel", "PI")

    # symbolic execution: path 2 - study is Closed
    def test_path_2(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Closed"
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Dr Patel", "PI")

    # symbolic execution: path 3 - role is Surgeon
    def test_path_3(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Dr Patel", "Surgeon")

    # symbolic execution: path 4 - name is empty
    def test_path_4(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "", "PI")

    # symbolic execution: path 5 - same person added twice
    def test_path_5(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Jo King", "Nurse")
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Jo King", "Nurse")

    # symbolic execution: path 6 - second PI
    def test_path_6(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Dr Patel", "PI")
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Dr Shah", "PI")

    # symbolic execution: path 7 - third coordinator
    def test_path_7(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Sam Lee", "Coordinator")
        sm.assign_staff("S001", "Mo Ali", "Coordinator")
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Tom Hill", "Coordinator")

    # symbolic execution: path 8 - sixth nurse
    def test_path_8(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        for i in range(5):
            sm.assign_staff("S001", "Nurse " + str(i), "Nurse")
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Jo King", "Nurse")

    # symbolic execution: path 9 - pharmacist with no PI
    def test_path_9(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Ali Khan", "Pharmacist")

    # symbolic execution: path 10 - first member is a PI
    def test_path_10(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Dr Patel", "PI")
        self.assertEqual([{"name": "Dr Patel", "role": "PI"}],
                         sm.studies[0]["staff"])

    # symbolic execution: path 11 - pharmacist once theres a PI
    def test_path_11(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Dr Patel", "PI")
        sm.assign_staff("S001", "Ali Khan", "Pharmacist")
        self.assertEqual("Pharmacist", sm.studies[0]["staff"][1]["role"])

    # symbolic execution: path 12 - coordinator next to 1 nurse
    def test_path_12(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Jo King", "Nurse")
        sm.assign_staff("S001", "Sam Lee", "Coordinator")
        self.assertEqual("Coordinator", sm.studies[0]["staff"][1]["role"])

    # symbolic execution: path 13 - nurse next to 1 coordinator
    def test_path_13(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Sam Lee", "Coordinator")
        sm.assign_staff("S001", "Jo King", "Nurse")
        self.assertEqual("Nurse", sm.studies[0]["staff"][1]["role"])


if __name__ == "__main__":
    unittest.main()
