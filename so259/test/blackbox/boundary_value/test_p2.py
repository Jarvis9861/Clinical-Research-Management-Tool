import unittest
from source.participant_manager import ParticipantManager
from source.study_manager import StudyManager

class EligibilityAgeLimits(unittest.TestCase):
    def check_birth_date(self, birth):
        studies = StudyManager()
        study = studies.create_study("test", 1, "2026-01-01", "2027-01-01", 20)
        studies.set_eligibility_criteria(study, 18, 65, "Any", [])
        studies.find_study(study)["status"]="Recruiting"
        people = ParticipantManager(studies)
        today = "2026-12-26"
        person = people.register_participant("test", birth, "F", [], today)
        return people.check_eligibility(person, study, today)

    def test_day_before_eighteenth_birthday(self):
        self.assertEqual(
            self.check_birth_date("2008-12-27"), "Age outside the eligible range"
        )

    def test_eighteenth_birthday(self):
        self.assertEqual(self.check_birth_date("2008-12-26"), "Eligible")

    def test_last_day_aged_sixty_five(self):
        self.assertEqual(self.check_birth_date("1960-12-27"), "Eligible")

    def test_sixty_sixth_birthday(self):
        self.assertEqual(
            self.check_birth_date("1960-12-26"), "Age outside the eligible range"
        )