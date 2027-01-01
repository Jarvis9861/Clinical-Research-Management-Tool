import unittest
from source.participant_manager import ParticipantManager

class ParticipantCodeStatements(unittest.TestCase):
    def setUp(self):
        self.today = "2026-12-26"
        self.people = ParticipantManager(None)
        self.pid = self.people.register_participant(
            "Alex Reed", "1995-12-27", "F", [], self.today
        )
        self.person = self.people.find_participant(self.pid)
        self.person.update(status="Enrolled", study_id="S001", site_name=" Le-i2cester ")
    #an unknown id reaches the error before a code can be generated
    def test_missing_participant(self):
        with self.assertRaisesRegex(ValueError, "Participant not found"):
            self.people.generate_participant_code("P999", self.today)
    #each row reaches a different error before any code is saved
    def test_missing_enrolment_details(self):
        for field, value, message in [
            ("status", "Registered", "Only enrolled participants"),
            ("site_name", " ", "Participant must have a site"),
            ("study_id", "", "Participant must have a study ID"),
            ("site_name", "A-1", "Site name must supply a three-letter prefix"),
        ]:
            with self.subTest(field=field, value=value):
                original = self.person[field]
                self.person[field] = value
                with self.assertRaisesRegex(ValueError, message):
                    self.people.generate_participant_code(self.pid, self.today)
                self.assertNotIn("participant_code", self.person)
                self.person[field] = original
    #an impossible date and a date before birth reach different errors
    def test_invalid_issue_dates(self):
        for value, message in [
            ("2026-02-30", "Dates must be valid"),
            ("1995-12-26", "Invalid date for issuing a participant code"),
        ]:
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, message):
                    self.people.generate_participant_code(self.pid, value)
                self.assertNotIn("participant_code", self.person)
    #the loop selects bands A to E and reaching its end selects F
    def test_age_bands_and_stored_codes(self):
        for birth, band in [
            ("2008-12-27", "A"), ("1995-12-27", "B"), ("1995-12-26", "C"),
            ("1980-12-26", "D"), ("1965-12-26", "E"), ("1950-12-26", "F"),
        ]:
            with self.subTest(birth=birth):
                pid = self.people.register_participant("Sam Reed", birth, "M", [], self.today)
                person = self.people.find_participant(pid)
                person.update(status="Enrolled", study_id="S001", site_name=" Le-i2cester ")
                expected = f"S001-LEI-{pid}-{band}"
                self.assertEqual(self.people.generate_participant_code(pid, self.today), expected)
                self.assertEqual(person["participant_code"], expected)
    #issue the code at age 30 and then return the saved code at age 31
    def test_existing_code_after_birthday(self):
        expected = f"S001-LEI-{self.pid}-B"
        self.assertEqual(self.people.generate_participant_code(self.pid, self.today), expected)
        self.assertEqual(self.people.generate_participant_code(self.pid, "2026-12-27"), expected)
        self.assertEqual(self.person["participant_code"], expected)
