import unittest

from source.study_manager import StudyManager


# S1: create study - one test for each TSL test frame (s1.tsl)
class TestCreateStudy(unittest.TestCase):

    # category partition: all valid (valid)
    def test_all_valid(self):
        sm = StudyManager()
        study_id = sm.create_study("Asthma Trial", 2, "2027-01-10",
                                   "2027-06-01", 100)
        self.assertEqual("S001", study_id)
        self.assertEqual("Planning", sm.studies[0]["status"])

    # category partition: title empty (error)
    def test_title_empty(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("", 2, "2027-01-10", "2027-06-01", 100)
        self.assertEqual(0, len(sm.studies))

    # category partition: title too long (error)
    def test_title_too_long(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("A" * 150, 2, "2027-01-10", "2027-06-01", 100)
        self.assertEqual(0, len(sm.studies))

    # category partition: title same as existing study (error)
    def test_title_same_as_existing_study(self):
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        with self.assertRaises(Exception):
            sm.create_study("asthma trial", 2, "2027-01-10", "2027-06-01",
                            100)
        self.assertEqual(1, len(sm.studies))

    # category partition: phase below 1 (error)
    def test_phase_below_1(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", -2, "2027-01-10", "2027-06-01",
                            100)

    # category partition: phase above 4 (error)
    def test_phase_above_4(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 7, "2027-01-10", "2027-06-01",
                            100)

    # category partition: dates wrong format (error)
    def test_dates_wrong_format(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 2, "10/01/2027", "2027-06-01",
                            100)

    # category partition: date does not exist (error)
    def test_date_does_not_exist(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 2, "2027-02-30", "2027-06-01",
                            100)

    # category partition: end not after start (error)
    def test_end_not_after_start(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 2, "2027-06-01", "2027-01-10",
                            100)

    # category partition: target below 1 (error)
    def test_target_below_1(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            -50)

    # category partition: target above 1000 (error)
    def test_target_above_1000(self):
        sm = StudyManager()
        with self.assertRaises(Exception):
            sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01",
                            5000)


if __name__ == "__main__":
    unittest.main()
