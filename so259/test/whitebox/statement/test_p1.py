import unittest
from source.participant_manager import ParticipantManager


class RegistrationStatements(unittest.TestCase):
    def setUp(self):
        self.people = ParticipantManager(None)
        self.inputs = dict(name=" Alex Reed ", date_of_birth="2000-12-27",
                           sex="F", conditions=[" Asthma "], today="2026-12-26")
    # register the first person and check the saved records
    def test_register_two_people(self):
        first = self.people.register_participant(**self.inputs)
        self.assertEqual(first, "P001")
        self.assertEqual(self.people.participants, [{
            "participant_id": first, "name": "Alex Reed",
            "date_of_birth": "2000-12-27", "sex": "F",
            "conditions": ["Asthma"], "status": "Registered",
        }])
        self.inputs["name"] = "Sam Carter"
        self.assertEqual(self.people.register_participant(**self.inputs), "P002")
    #subtract 1 from the age because the birthday is tomorrow. the participant is 120 in the example so will suceed
    def test_birthday_adjustment(self):
        self.inputs["date_of_birth"] = "1905-12-27"
        self.assertEqual(self.people.register_participant(**self.inputs), "P001")
    #find the existing person and raise a duplicate error
    def test_duplicate(self):
        self.people.register_participant(**self.inputs)
        self.inputs["name"] = "ALEX REED"
        with self.assertRaises(ValueError):
            self.people.register_participant(**self.inputs)
        self.assertEqual(len(self.people.participants), 1)
    #each row reacher its own error. no record should be saved
    def test_validation_statements(self):
        cases = [
            ("blank name", "name", " "),
            ("digit in name", "name", "Alex2"),
            ("date parsing exception", "date_of_birth", "2000-02-30"),
            ("date format check", "date_of_birth", "20001227"),
            ("future birth", "date_of_birth", "2026-12-27"),
            ("age above 120", "date_of_birth", "1905-12-26"),
            ("invalid sex", "sex", "unknown"),
            ("blank condition", "conditions", [" "]),
        ]
        for target, field, value in cases:
            with self.subTest(statement=target):
                inputs = self.inputs.copy()
                inputs[field] = value
                with self.assertRaises(ValueError):
                    self.people.register_participant(**inputs)
                self.assertEqual(self.people.participants, [])
