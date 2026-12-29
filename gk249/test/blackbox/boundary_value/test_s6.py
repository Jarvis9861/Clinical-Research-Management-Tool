import unittest

from source.study_manager import StudyManager


# S6: assign staff - tests on and either side of each limit
class TestAssignStaff(unittest.TestCase):

    # boundary value: first pi (valid)
    def test_first_pi(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Ann", "PI")
        self.assertEqual(1, len(sm.studies[0]["staff"]))

    # boundary value: second pi (error)
    def test_second_pi(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Ann", "PI")
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Eve", "PI")

    # boundary value: second coordinator (valid)
    def test_second_coordinator(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Ben", "Coordinator")
        sm.assign_staff("S001", "Bea", "Coordinator")
        self.assertEqual(2, len(sm.studies[0]["staff"]))

    # boundary value: third coordinator (error)
    def test_third_coordinator(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Ben", "Coordinator")
        sm.assign_staff("S001", "Bea", "Coordinator")
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Bob", "Coordinator")

    # boundary value: fifth nurse (valid)
    def test_fifth_nurse(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        for number in range(4):
            sm.assign_staff("S001", "Nurse " + str(number), "Nurse")
        sm.assign_staff("S001", "Nurse 4", "Nurse")
        self.assertEqual(5, len(sm.studies[0]["staff"]))

    # boundary value: sixth nurse (error)
    def test_sixth_nurse(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        for number in range(5):
            sm.assign_staff("S001", "Nurse " + str(number), "Nurse")
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Nurse 5", "Nurse")

    # boundary value: pharmacist with 0 pis (error)
    def test_pharmacist_with_0_pis(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.assign_staff("S001", "Dev", "Pharmacist")

    # boundary value: pharmacist with 1 pi (valid)
    def test_pharmacist_with_1_pi(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        sm.assign_staff("S001", "Ann", "PI")
        sm.assign_staff("S001", "Dev", "Pharmacist")
        self.assertEqual("Pharmacist", sm.studies[0]["staff"][-1]["role"])


if __name__ == "__main__":
    unittest.main()
