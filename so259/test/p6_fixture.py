#created fixture file so that i could create a sample study and participants so that i didnt have to repeat it for each test. only applies from user story p4 to p9. p1 to p3 are exempt from this.
import unittest
from copy import deepcopy

from source.participant_manager import ParticipantManager
from source.visit_manager import VisitManager
from source.safety_manager import SafetyManager


class WithdrawalFixture(unittest.TestCase):
    def setUp(self):
        self.people = ParticipantManager(None)
        self.pid = self.people.register_participant("Alex", "2000-01-01", "F", [], "2026-12-29")
        self.person = self.people.find_participant(self.pid)
        self.person.update(status="Enrolled", enrolment_date="2026-12-20", study_id="S001")
        self.visits = VisitManager(self.people).visits
        self.events = SafetyManager(self.people).adverse_events
        self.args = dict(participant_id=self.pid, reason="participant choice",
                         withdrawal_date="2026-12-27", keep_data=True, today="2026-12-29")

    def withdraw(self, **changes):
        return self.people.withdraw_participant(**{**self.args, **changes},
        visits=self.visits, adverse_events=self.events)

    def reject(self, message, **changes):
        before = deepcopy((self.person, self.visits, self.events))
        with self.assertRaisesRegex(ValueError, message):
            self.withdraw(**changes)
        self.assertEqual((self.person, self.visits, self.events), before)
