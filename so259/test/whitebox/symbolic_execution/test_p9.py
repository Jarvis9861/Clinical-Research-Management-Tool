import unittest
from source.participant_manager import ParticipantManager
# P9: Search participants - symbolic execution tests
# L = minimum age; U = maximum age; A = completed years on search date.
# Six records in fixed order; each result is sorted by the integer part of its ID.

# path 1: study, status and age must all match -> P999 and P1000
# path 2: no filters supplied -> all 6 IDs in numeric order
# path 3: status is Completed and nobody matches -> empty list
# path 4: status is Pending -> status error
# path 5: L = -1, U = 121 or L = 18.5 -> reject each invalid limit
# path 6: L = 65 and U = 18 -> minimum exceeds maximum
# path 7: age filter supplied and date is 30 th February -> date error
# path 8: age filter supplied and date has no dashes -> format error
class TestSearch(unittest.TestCase):

    #path 1 - study, status and age must all match -> P999 and P1000
    def test_path_1(self):
        people = ParticipantManager(None)
        people.participants = [
            dict(participant_id="P1000", study_id="S001", status="Enrolled", date_of_birth="1996-12-26"),
            dict(participant_id="P997", study_id="S002", status="Enrolled", date_of_birth="1996-12-26"),
            dict(participant_id="P996", study_id="S001", status="Withdrawn", date_of_birth="1996-12-26"),
            dict(participant_id="P995", study_id="S001", status="Enrolled", date_of_birth="2008-12-27"),
            dict(participant_id="P994", study_id="S001", status="Enrolled", date_of_birth="1960-12-26"),
            dict(participant_id="P999", study_id="S001", status="Enrolled", date_of_birth="2008-12-26"),
        ]
        result = people.search_participants("S001", "Enrolled", 18, 65, "2026-12-26")
        self.assertEqual(result, ["P999", "P1000"])

    #path 2 - no filters supplied -> all six IDs in numeric order
    def test_path_2(self):
        people = ParticipantManager(None)
        people.participants = [
            dict(participant_id="P1000", study_id="S001", status="Enrolled", date_of_birth="1996-12-26"),
            dict(participant_id="P997", study_id="S002", status="Enrolled", date_of_birth="1996-12-26"),
            dict(participant_id="P996", study_id="S001", status="Withdrawn", date_of_birth="1996-12-26"),
            dict(participant_id="P995", study_id="S001", status="Enrolled", date_of_birth="2008-12-27"),
            dict(participant_id="P994", study_id="S001", status="Enrolled", date_of_birth="1960-12-26"),
            dict(participant_id="P999", study_id="S001", status="Enrolled", date_of_birth="2008-12-26"),
        ]
        result = people.search_participants(None, None, None, None, "2026-12-26")
        self.assertEqual(result, ["P994", "P995", "P996", "P997", "P999", "P1000"])

    #path 3 - status is Completed and nobody matches -> empty list
    def test_path_3(self):
        people = ParticipantManager(None)
        people.participants = [
            dict(participant_id="P1000", study_id="S001", status="Enrolled", date_of_birth="1996-12-26"),
            dict(participant_id="P997", study_id="S002", status="Enrolled", date_of_birth="1996-12-26"),
            dict(participant_id="P996", study_id="S001", status="Withdrawn", date_of_birth="1996-12-26"),
            dict(participant_id="P995", study_id="S001", status="Enrolled", date_of_birth="2008-12-27"),
            dict(participant_id="P994", study_id="S001", status="Enrolled", date_of_birth="1960-12-26"),
            dict(participant_id="P999", study_id="S001", status="Enrolled", date_of_birth="2008-12-26"),
        ]
        result = people.search_participants(None, "Completed", None, None, "2026-12-26")
        self.assertEqual(result, [])

    #path 4 - status is Pending causes status error
    def test_path_4(self):
        people = ParticipantManager(None)
        with self.assertRaises(ValueError):
            people.search_participants(None, "Pending", None, None, "2026-12-26")

    #path 5 - L = -1, U = 121 or L = 18.5 -> reject each invalid limit
    def test_path_5(self):
        people = ParticipantManager(None)
        with self.assertRaises(ValueError):
            people.search_participants(None, None, -1, None, "2026-12-26")
        with self.assertRaises(ValueError):
            people.search_participants(None, None, None, 121, "2026-12-26")
        with self.assertRaises(ValueError):
            people.search_participants(None, None, 18.5, None, "2026-12-26")

    #path 6 - L = 65 and U = 18 -> minimum exceeds maximum
    def test_path_6(self):
        people = ParticipantManager(None)
        with self.assertRaises(ValueError):
            people.search_participants(None, None, 65, 18, "2026-12-26")

    #path 7 - age filter supplied and date is 30 th February which causes date error
    def test_path_7(self):
        people = ParticipantManager(None)
        with self.assertRaises(ValueError):
            people.search_participants(None, None, 18, None, "2026-02-30")

    #path 8 - age filter supplied and date has no dashes throws format error
    def test_path_8(self):
        people = ParticipantManager(None)
        with self.assertRaises(ValueError):
            people.search_participants(None, None, 18, None, "20261226")

if __name__ == "__main__":
    unittest.main()
