import unittest
from source.participant_manager import ParticipantManager
# P1: Register participant - symbolic execution tests
# N = trimmed name length; A = completed years; H = existing participant list.


# path 1: trimmed name is empty -> name error
# path 2: N >= 60 (choose 60) -> name length error
# path 3: N < 60 but name contains a digit -> name error
# path 4: birthdate cannot be read -> date error
# path 5: birthdate can be read but has no dashes -> format error
# path 6: birthdate is one day after today -> future birth error
# path 7: A = 2026 - 1905 = 121 -> age error
# path 8: sex is X -> unsupported sex error
# path 9: first condition is blank -> condition error
# path 10: birthday is tomorrow, A = 121 - 1 = 120 -> save P001
# path 11: no existing records, then one different person -> issue P001 then P002
# path 12: same birthdate and same name ignoring case -> duplicate error

class TestRegistration(unittest.TestCase):

    #path 1 - trimmed name is empty producing a name error
    def test_path_1(self):
        people = ParticipantManager(None)
        with self.assertRaises(ValueError):
            people.register_participant(" ", "2000-12-27", "F", [" Asthma "], "2026-12-26")
        self.assertEqual(people.participants, [])

    #path 2 - N >= 60 (choose 60) producing a name length error
    def test_path_2(self):
        people = ParticipantManager(None)
        with self.assertRaises(ValueError):
            people.register_participant("A" * 60, "2000-12-27", "F", [" Asthma "], "2026-12-26")
        self.assertEqual(people.participants, [])

    #path 3 - N < 60 but name contains a digit produces a name error
    def test_path_3(self):
        people = ParticipantManager(None)
        with self.assertRaises(ValueError):
            people.register_participant("Alex2", "2000-12-27", "F", [" Asthma "], "2026-12-26")
        self.assertEqual(people.participants, [])

    #path 4 - birthdate cannot be read generating a date error
    def test_path_4(self):
        people = ParticipantManager(None)
        with self.assertRaises(ValueError):
            people.register_participant(" Alex Reed ", "2000-02-30", "F", [" Asthma "], "2026-12-26")
        self.assertEqual(people.participants, [])

    #path 5 - birthdate can be read but has no dashes producing a format error
    def test_path_5(self):
        people = ParticipantManager(None)
        with self.assertRaises(ValueError):
            people.register_participant(" Alex Reed ", "20001227", "F", [" Asthma "], "2026-12-26")
        self.assertEqual(people.participants, [])

    #path 6 - birth is one day after today -> future birth error
    def test_path_6(self):
        people = ParticipantManager(None)
        with self.assertRaises(ValueError):
            people.register_participant(" Alex Reed ", "2026-12-27", "F", [" Asthma "], "2026-12-26")
        self.assertEqual(people.participants, [])

    #path 7 - A = 2026 - 1905 = 121 produces age error
    def test_path_7(self):
        people = ParticipantManager(None)
        with self.assertRaises(ValueError):
            people.register_participant(" Alex Reed ", "1905-12-26", "F", [" Asthma "], "2026-12-26")
        self.assertEqual(people.participants, [])

    #path 8 - sex is X generating a unsupported sex error
    def test_path_8(self):
        people = ParticipantManager(None)
        with self.assertRaises(ValueError):
            people.register_participant(" Alex Reed ", "2000-12-27", "X", [" Asthma "], "2026-12-26")
        self.assertEqual(people.participants, [])

    #path 9 - first condition is blank producing a condition error
    def test_path_9(self):
        people = ParticipantManager(None)
        with self.assertRaises(ValueError):
            people.register_participant(" Alex Reed ", "2000-12-27", "F", [" "], "2026-12-26")
        self.assertEqual(people.participants, [])

    #path 10 - birthday is tomorrow, A = 121 - 1 = 120 which saves P001
    def test_path_10(self):
        people = ParticipantManager(None)
        self.assertEqual(people.register_participant(" Alex Reed ", "1905-12-27", "F", [" Asthma "], "2026-12-26"), "P001")

    #path 11 - no existing records, then one different person. action is to issue P001 then P002
    def test_path_11(self):
        people = ParticipantManager(None)
        self.assertEqual(people.register_participant(" Alex Reed ", "2000-12-27", "F", [" Asthma "], "2026-12-26"), "P001")
        person = people.find_participant("P001")
        self.assertEqual(person["name"], "Alex Reed")
        self.assertEqual(person["conditions"], ["Asthma"])
        self.assertEqual(people.register_participant("Sam Carter", "2000-12-27", "F", [" Asthma "], "2026-12-26"), "P002")

    #path 12 - same birthdate and same name ignoring case causes duplicate error
    def test_path_12(self):
        people = ParticipantManager(None)
        self.assertEqual(people.register_participant(" Alex Reed ", "2000-12-27", "F", [" Asthma "], "2026-12-26"), "P001")
        with self.assertRaises(ValueError):
            people.register_participant("ALEX REED", "2000-12-27", "F", [" Asthma "], "2026-12-26")
        self.assertEqual(len(people.participants), 1)

if __name__ == "__main__":
    unittest.main()
