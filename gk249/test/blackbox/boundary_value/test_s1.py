import unittest

from source.study_manager import StudyManager


# S1: create study - tests on and either side of each limit
class TestCreateStudy(unittest.TestCase):

    # boundary value: title 1 character (valid)
    def test_title_1_character(self):
        sm = StudyManager()
        study_id = sm.create_study("A", 2, "2027-01-10", "2027-06-01", 100)
        self.assertEqual("S001", study_id)

    # boundary value: title 99 characters (valid)
    def test_title_99_characters(self):
        sm = StudyManager()
        study_id = sm.create_study("A" * 99, 2, "2027-01-10", "2027-06-01",
                                   100)
        self.assertEqual("S001", study_id)

    # boundary value: title 100 characters (error)
    def test_title_100_characters(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("A" * 100, 2, "2027-01-10", "2027-06-01", 100)

    # boundary value: phase 0 (error)
    def test_phase_0(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 0, "2027-01-10", "2027-06-01",
                            100)

    # boundary value: phase 1 (valid)
    def test_phase_1(self):
        sm = StudyManager()
        study_id = sm.create_study("Asthma Trial", 1, "2027-01-10",
                                   "2027-06-01", 100)
        self.assertEqual("S001", study_id)

    # boundary value: phase 4 (valid)
    def test_phase_4(self):
        sm = StudyManager()
        study_id = sm.create_study("Asthma Trial", 4, "2027-01-10",
                                   "2027-06-01", 100)
        self.assertEqual("S001", study_id)

    # boundary value: phase 5 (error)
    def test_phase_5(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 5, "2027-01-10", "2027-06-01",
                            100)

    # boundary value: end same day as start (error)
    def test_end_same_day_as_start(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-01-10",
                            100)

    # boundary value: end one day after start (valid)
    def test_end_one_day_after_start(self):
        sm = StudyManager()
        study_id = sm.create_study("Asthma Trial", 2, "2027-01-10",
                                   "2027-01-11", 100)
        self.assertEqual("S001", study_id)

    # boundary value: target 0 (error)
    def test_target_0(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 0)

    # boundary value: target 1 (valid)
    def test_target_1(self):
        sm = StudyManager()
        study_id = sm.create_study("Asthma Trial", 2, "2027-01-10",
                                   "2027-06-01", 1)
        self.assertEqual("S001", study_id)

    # boundary value: target 1000 (valid)
    def test_target_1000(self):
        sm = StudyManager()
        study_id = sm.create_study("Asthma Trial", 2, "2027-01-10",
                                   "2027-06-01", 1000)
        self.assertEqual("S001", study_id)

    # boundary value: target 1001 (error)
    def test_target_1001(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            1001)


if __name__ == "__main__":
    unittest.main()
