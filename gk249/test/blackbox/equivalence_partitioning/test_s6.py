import unittest

from source.study_manager import StudyManager


# S6: assign staff - one test for each TSL test frame (s6.tsl)
class TestAssignStaff(unittest.TestCase):

    # category partition: role pi (valid)
    def test_role_pi(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Ann", "PI")
        self.assertEqual("PI", sm.studies[0]["staff"][-1]["role"])

    # category partition: role coordinator (valid)
    def test_role_coordinator(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Ben", "Coordinator")
        self.assertEqual("Coordinator", sm.studies[0]["staff"][-1]["role"])

    # category partition: role nurse (valid)
    def test_role_nurse(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Cara", "Nurse")
        self.assertEqual("Nurse", sm.studies[0]["staff"][-1]["role"])

    # category partition: pharmacist with a pi (valid)
    def test_pharmacist_with_a_pi(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Ann", "PI")
        sm.assign_staff("S001", "Dev", "Pharmacist")
        self.assertEqual("Pharmacist", sm.studies[0]["staff"][-1]["role"])

    # category partition: study not found (error)
    def test_study_not_found(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.assign_staff("S999", "Ann", "PI")

    # category partition: study closed (error)
    def test_study_closed(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.studies[0]["status"] = "Closed"
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Ann", "PI")

    # category partition: staff name empty (error)
    def test_staff_name_empty(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "", "Nurse")

    # category partition: person already has a role (error)
    def test_person_already_has_a_role(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Ann", "PI")
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "ann", "Nurse")
        self.assertEqual(1, len(sm.studies[0]["staff"]))

    # category partition: pharmacist without a pi (error)
    def test_pharmacist_without_a_pi(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Dev", "Pharmacist")

    # category partition: role not valid (error)
    def test_role_not_valid(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Ann", "Doctor")

    # category partition: second pi (error)
    def test_second_pi(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Ann", "PI")
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Eve", "PI")
        self.assertEqual(1, len(sm.studies[0]["staff"]))

    # category partition: third coordinator (error)
    def test_third_coordinator(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Ben", "Coordinator")
        sm.assign_staff("S001", "Bea", "Coordinator")
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Bob", "Coordinator")

    # category partition: sixth nurse (error)
    def test_sixth_nurse(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        for number in range(5):
            sm.assign_staff("S001", "Nurse " + str(number), "Nurse")
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Nurse 5", "Nurse")
        self.assertEqual(5, len(sm.studies[0]["staff"]))


if __name__ == "__main__":
    unittest.main()
