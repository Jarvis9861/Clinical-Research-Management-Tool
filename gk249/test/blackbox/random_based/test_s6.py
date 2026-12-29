import random
import unittest

from source.study_manager import StudyManager


# S6: assign staff - random inputs, checked against the acceptance criteria
class TestAssignStaff(unittest.TestCase):

    # random based: 50 random roles, some of them not valid
    def test_random_roles(self):
        random.seed(15)
        roles = ["PI", "Coordinator", "Nurse", "Pharmacist", "Doctor", "pi"]
        for i in range(50):
            role = random.choice(roles)
            sm = StudyManager()
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            100)
            if role in ["PI", "Coordinator", "Nurse"]:
                sm.assign_staff("S001", "Ann", role)
                self.assertEqual(role, sm.studies[0]["staff"][0]["role"])
            else:
                with self.assertRaises(Exception):
                    sm.assign_staff("S001", "Ann", role)

    # random based: 20 studies, each given 15 random staff members
    def test_random_staff_lists(self):
        random.seed(16)
        roles = ["PI", "Coordinator", "Nurse", "Pharmacist"]
        for i in range(20):
            sm = StudyManager()
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            100)
            pis = 0
            coordinators = 0
            nurses = 0
            added = 0
            for number in range(15):
                role = random.choice(roles)
                name = "Person " + str(number)
                valid = True
                if role == "PI" and pis >= 1:
                    valid = False
                if role == "Coordinator" and coordinators >= 2:
                    valid = False
                if role == "Nurse" and nurses >= 5:
                    valid = False
                if role == "Pharmacist" and pis == 0:
                    valid = False
                if valid:
                    sm.assign_staff("S001", name, role)
                    added = added + 1
                    if role == "PI":
                        pis = pis + 1
                    if role == "Coordinator":
                        coordinators = coordinators + 1
                    if role == "Nurse":
                        nurses = nurses + 1
                else:
                    with self.assertRaises(Exception):
                        sm.assign_staff("S001", name, role)
            self.assertEqual(added, len(sm.studies[0]["staff"]))


if __name__ == "__main__":
    unittest.main()
