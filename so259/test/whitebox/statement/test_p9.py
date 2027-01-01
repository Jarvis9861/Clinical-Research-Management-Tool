import unittest
from source.participant_manager import ParticipantManager

class SearchStatements(unittest.TestCase):
    #ids are not in order so tests can check the sorting statement
    def setUp(self):
        self.people = ParticipantManager(None)
        self.today = "2026-12-26"
        rows = [
            ("P1000", "S001", "Enrolled", "1996-12-26"),
            ("P997", "S002", "Enrolled", "1996-12-26"),
            ("P996", "S001", "Withdrawn", "1996-12-26"),
            ("P995", "S001", "Enrolled", "2008-12-27"),
            ("P994", "S001", "Enrolled", "1960-12-26"),
            ("P999", "S001", "Enrolled", "2008-12-26"),
        ]
        for pid, study, status, birth in rows:
            self.people.participants.append(dict(participant_id=pid, study_id=study,
                                                 status=status, date_of_birth=birth))
        self.filters = dict(study_id=None, status=None, min_age=None, max_age=None,
                            today=self.today)

    def search(self, **changes):
        filters = self.filters.copy()
        filters.update(changes)
        return self.people.search_participants(**filters)
    # each filter skips a record. P995 is still 17 due to the birthday being tommorow
    def test_all_filters(self):
        self.assertEqual(self.search(study_id="S001", status="Enrolled", min_age=18, max_age=65),
                         ["P999", "P1000"])
    #add every id and return them sorted by their number
    def test_no_filters(self):
        self.assertEqual(self.search(), ["P994", "P995", "P996", "P997", "P999", "P1000"])
    #skip every record and return an empty list
    def test_no_matches(self):
        self.assertEqual(self.search(status="Completed"), [])
    #pending reaches the unknown status error
    def test_unknown_status(self):
        with self.assertRaisesRegex(ValueError, "Unknown participant status"):
            self.search(status="Pending")
    #a negative age and a age over 120 and a decimal reach the same age filter error
    def test_invalid_age_limits(self):
        for filters in [dict(min_age=-1), dict(max_age=121), dict(min_age=18.5)]:
            with self.subTest(filters=filters):
                with self.assertRaisesRegex(ValueError, "Age filters must be whole numbers"):
                    self.search(**filters)
    #a minimum above the maximum raises the reversed limits error
    def test_reversed_limits(self):
        with self.assertRaisesRegex(ValueError, "Minimum age cannot exceed maximum age"):
            self.search(min_age=65, max_age=18)
    #using an age filter makes the search read the date and reject 30th of feb
    def test_impossible_date(self):
        with self.assertRaisesRegex(ValueError, "Search date must be a valid"):
            self.search(min_age=18, today="2026-02-30")
    #the format is rejected due to no dashes
    def test_compact_date(self):
        with self.assertRaisesRegex(ValueError, "Search date must use YYYY-MM-DD"):
            self.search(max_age=65, today="20261226")
