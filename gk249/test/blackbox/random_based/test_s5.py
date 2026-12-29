import random
import unittest

from source.study_manager import StudyManager


# S5: add site - random inputs, checked against the acceptance criteria
class TestAddSite(unittest.TestCase):

    # random based: 50 random capacities from -10 to 250 (target is 100)
    def test_random_capacities(self):
        random.seed(13)
        for i in range(50):
            capacity = random.randint(-10, 250)
            sm = StudyManager()
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            100)
            if capacity >= 1 and capacity <= 100:
                sm.add_site("S001", "Leicester Royal", capacity)
                self.assertEqual(capacity,
                                 sm.studies[0]["sites"][0]["capacity"])
            else:
                with self.assertRaises(Exception):
                    sm.add_site("S001", "Leicester Royal", capacity)

    # random based: 20 studies, each given random sites until one is refused
    def test_random_total_capacity(self):
        random.seed(14)
        for i in range(20):
            sm = StudyManager()
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            100)
            total = 0
            added = 0
            for number in range(12):
                capacity = random.randint(1, 100)
                name = "Site " + str(number)
                if total + capacity <= 200 and added < 10:
                    sm.add_site("S001", name, capacity)
                    total = total + capacity
                    added = added + 1
                else:
                    with self.assertRaises(Exception):
                        sm.add_site("S001", name, capacity)
            self.assertEqual(added, len(sm.studies[0]["sites"]))


if __name__ == "__main__":
    unittest.main()
