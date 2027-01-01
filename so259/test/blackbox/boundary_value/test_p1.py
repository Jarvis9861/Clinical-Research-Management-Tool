import unittest

from source.participant_manager import ParticipantManager

class RegistrationBoundaries(unittest.TestCase):
    #test checks the name length, future birth dates and the oldest age that is allowed
    def test_name_and_birth_date_limits(self):
        cases = [
            ("A" * 59, "2000-01-01", True),
            ("A" * 60, "2000-01-01", False),
            ("Alpesh", "2026-12-26", True),
            ("Alpesh", "2026-12-69", False),
            ("Alpesh", "1906-12-27", True),
            ("Alpesh", "1905-12-26", False),
        ]
        for name, birth, valid in cases:
           with self.subTest(name=name, birth=birth):
                manager = ParticipantManager(None)
                if valid:
                    self.assertEqual(manager.register_participant(name, birth, "F", [], "2026-12-26"), "P001")
                else:
                    with self.assertRaises(ValueError):
                        manager.register_participant(name, birth, "F", [], "2026-12-26")
                        self.assertEqual(manager.participants, [])