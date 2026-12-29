import random
import unittest

from source.study_manager import StudyManager


# S8: search studies - random inputs, checked against the acceptance criteria
class TestSearchStudies(unittest.TestCase):

    # random based: 50 random searches with random phases and statuses
    def test_random_phase_and_status(self):
        random.seed(17)
        statuses = ["Planning", "Recruiting", "Active", "Closed", "Archived",
                    "Finished", None]
        sm = StudyManager()
        for number in range(10):
            sm.create_study("Study " + str(number), random.randint(1, 4),
                            "2027-01-10", "2027-06-01", 100)
            sm.studies[number]["status"] = random.choice(statuses[:5])
        for i in range(50):
            phase = random.choice([None, -1, 0, 1, 2, 3, 4, 5, 8])
            status = random.choice(statuses)
            valid = True
            if phase is not None and (phase < 1 or phase > 4):
                valid = False
            if status == "Finished":
                valid = False
            if valid:
                expected = []
                for study in sm.studies:
                    if phase is not None and study["phase"] != phase:
                        continue
                    if status is not None and study["status"] != status:
                        continue
                    expected.append(study["study_id"])
                results = sm.search_studies(phase, status, None)
                ids = []
                for study in results:
                    ids.append(study["study_id"])
                self.assertEqual(expected, ids)
            else:
                with self.assertRaises(Exception):
                    sm.search_studies(phase, status, None)

    # random based: 50 random keyword lengths from 0 to 70
    def test_random_keyword_lengths(self):
        random.seed(18)
        sm = StudyManager()
        sm.create_study("Asthma Trial", 2, "2027-01-10", "2027-06-01", 100)
        for i in range(50):
            length = random.randint(0, 70)
            keyword = "a" * length
            if length >= 1 and length <= 50:
                results = sm.search_studies(None, None, keyword)
                if length == 1:
                    self.assertEqual(1, len(results))
                else:
                    self.assertEqual(0, len(results))
            else:
                with self.assertRaises(Exception):
                    sm.search_studies(None, None, keyword)


if __name__ == "__main__":
    unittest.main()
