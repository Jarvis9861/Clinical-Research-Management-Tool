#created fixture file so that i could create a sample study and participants so that i didnt have to repeat it for each test. only applies from user story p4 to p9. p1 to p3 are exempt from this.
import unittest
from source.participant_manager import ParticipantManager


class SearchFixture(unittest.TestCase):
    def setUp(self):
        self.people = ParticipantManager(None)
        self.people.participants = [
            dict(participant_id="P1000", status="Enrolled", study_id="S001",
                 date_of_birth="1996-12-31"),
            dict(participant_id="P002", status="Registered", date_of_birth="2026-12-31"),
            dict(participant_id="P999", status="Withdrawn", study_id="S001",
                 date_of_birth="1906-12-31"),
            dict(participant_id="P003", status="Enrolled", study_id="S002",
                 date_of_birth="1996-12-31"),
        ]

    def search(self, study=None, status=None, low=None, high=None, today="2026-12-31"):
        return self.people.search_participants(study, status, low, high, today)
