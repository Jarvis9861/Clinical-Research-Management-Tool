import unittest

from source.participant_manager import ParticipantManager

class RegisterParticipant(unittest.TestCase):
    def test_invalid_input_classes(self):
        cases = [
            ("  ", "2001-01-01", "M", []),
            ("Alpesh2", "2001-01-01", "M", []),
            ("Alpesh", "2001-02-29", "M", []),
            ("Alpesh", "2001-01-01", "Z", []),
            ("Alpesh", "2001-02-23", "M", "test"),
        ]
        for args in cases:
            with self.subTest(args=args):
                manager = ParticipantManager(None)
                with self.assertRaises(ValueError):
                    manager.register_participant(*args, today="2026-12-26")
                    self.assertEqual(manager.participants, [])

        def test_new_duplicate_and_distinct_people(self):
            manager = ParticipantManager(None)
            first = manager.register_participant("Alpesh", "2000-02-29", "M", ["test"], "2026-12-26")
            self.assertEqual(manager.find_participant(first), {
                "participant_id": "P001", "name": "Alpesh", "date_of_birth": "2000-02-29", "sex": "M", "conditions": ["test"], "status": "Registered",
            })
            with self.assertRaises(ValueError):
                manager.register_participant("aLpESh", "2000-02-29", "M", [],"2026-12-26")
                self.assertEqual(len(manager.participants), 1)
                second = manager.register_participant("Alpesh", "2001-03-01", "F", [], "2026-12-26")
                self.assertEqual(second, "P002")