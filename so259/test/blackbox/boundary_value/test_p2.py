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
    #test checks that a participant that is one day before turning 18 cant enroll due to age
    def test_day_before_eighteenth_birthday(self):
        self.assertEqual(
            self.check_birth_date("2008-12-27"), "Age outside the eligible range"
        )
    #test checks that a participant who has turned 18 on the day is eligible
    def test_eighteenth_birthday(self):
        self.assertEqual(self.check_birth_date("2008-12-26"), "Eligible")
    #test checks that a participant is still eligible on their last day being aged 65
    def test_last_day_aged_sixty_five(self):
        self.assertEqual(self.check_birth_date("1960-12-27"), "Eligible")
    #test checks that the participant is too old as it would be 66th birthday which is outside the range
    def test_sixty_sixth_birthday(self):
        self.assertEqual(
            self.check_birth_date("1960-12-26"), "Age outside the eligible range"
        )