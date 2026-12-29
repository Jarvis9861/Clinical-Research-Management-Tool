import random
import unittest

from source.study_manager import StudyManager


# S1: create study - random inputs, checked against the acceptance criteria
class TestCreateStudy(unittest.TestCase):

    # random based: 50 random phases from -10 to 15
    def test_random_phases(self):
        random.seed(1)
        for i in range(50):
            phase = random.randint(-10, 15)
            sm = StudyManager()
            if phase >= 1 and phase <= 4:
                study_id = sm.create_study("Asthma Trial", phase,
                                           "2027-01-10", "2027-06-01", 100)
                self.assertEqual("S001", study_id)
            else:
                with self.assertRaises(Exception):
                    sm.create_study("Asthma Trial", phase, "2027-01-10",
                                    "2027-06-01", 100)

    # random based: 50 random targets from -100 to 2000
    def test_random_targets(self):
        random.seed(2)
        for i in range(50):
            target = random.randint(-100, 2000)
            sm = StudyManager()
            if target >= 1 and target <= 1000:
                study_id = sm.create_study("Asthma Trial", 2, "2027-01-10",
                                           "2027-06-01", target)
                self.assertEqual("S001", study_id)
            else:
                with self.assertRaises(Exception):
                    sm.create_study("Asthma Trial", 2, "2027-01-10",
                                    "2027-06-01", target)

    # random based: 50 random title lengths from 0 to 150
    def test_random_title_lengths(self):
        random.seed(3)
        for i in range(50):
            length = random.randint(0, 150)
            title = "A" * length
            sm = StudyManager()
            if length >= 1 and length < 100:
                study_id = sm.create_study(title, 2, "2027-01-10",
                                           "2027-06-01", 100)
                self.assertEqual("S001", study_id)
            else:
                with self.assertRaises(Exception):
                    sm.create_study(title, 2, "2027-01-10", "2027-06-01",
                                    100)

    # random based: 50 random end days in January, start is 15 January
    def test_random_end_dates(self):
        random.seed(4)
        for i in range(50):
            day = random.randint(1, 31)
            end_date = "2027-01-" + str(day).zfill(2)
            sm = StudyManager()
            if day > 15:
                study_id = sm.create_study("Asthma Trial", 2, "2027-01-15",
                                           end_date, 100)
                self.assertEqual("S001", study_id)
            else:
                with self.assertRaises(Exception):
                    sm.create_study("Asthma Trial", 2, "2027-01-15",
                                    end_date, 100)


if __name__ == "__main__":
    unittest.main()
