import unittest
from copy import deepcopy
from source.participant_manager import ParticipantManager


class WithdrawalStatements(unittest.TestCase):
    def setUp(self):
        self.people = ParticipantManager(None)
        self.pid = self.people.register_participant("Alex Reed", "1995-01-01", "F", [], "2026-12-01")
        self.person = self.people.find_participant(self.pid)
        self.person.update(status="Enrolled", enrolment_date="2026-12-01")
        self.visits = [
            {"participant_id": self.pid, "status": "Scheduled", "scheduled_date": "2026-12-21"},
            {"participant_id": self.pid, "status": "Scheduled", "scheduled_date": "2026-12-20"},
            {"participant_id": "P999", "status": "Scheduled", "scheduled_date": "2026-12-21"},
            {"participant_id": self.pid, "status": "Completed", "scheduled_date": "2026-12-19"},
        ]
        self.args = dict(participant_id=self.pid, reason="Participant Choice",
                         withdrawal_date="2026-12-20", keep_data=False, today="2026-12-26",
                         visits=self.visits, adverse_events=[])
    #a rejected withdrawal must preseve both the participant record and the visits
    def reject(self, message, **changes):
        before = deepcopy((self.person, self.visits))
        args = self.args.copy()
        args.update(changes)
        with self.assertRaisesRegex(ValueError, message):
            self.people.withdraw_participant(**args)
        self.assertEqual((self.person, self.visits), before)
    #an unknown id raises the missing participant error.
    def test_participant_missing(self):
        self.reject("Participant not found", participant_id="P999")
    #the status check rejects withdrawal for a registered participant
    def test_participant_not_enrolled(self):
        self.person["status"] = "Registered"
        self.reject("Only enrolled participants")
    #a reason outside the allowed list raises an error
    def test_unknown_reason(self):
        self.reject("Unknown withdrawal reason", reason="other")
    #the text "no" reaches the error for an invalid choice of either true/false
    def test_invalid_retention_choice(self):
        self.reject("Choose whether to keep", keep_data="no")
    #31 nov runs data reading error
    def test_date_parsing_error(self):
        self.reject("Dates must be valid", withdrawal_date="2026-11-31")
    #the date is rejected due to format
    def test_date_format_check(self):
        self.reject("Dates must use YYYY-MM-DD", withdrawal_date="20261220")
    #dates before enrollment and after today both reach the data range error
    def test_date_outside_enrolment_period(self):
        for value in ("2026-11-30", "2026-12-27"):
            with self.subTest(withdrawal_date=value):
                self.reject("Withdrawal must be between", withdrawal_date=value)
    #searching another persons event reaches missing event error
    def test_adverse_event_belongs_to_another_person(self):
        self.reject("No adverse event reported", reason="adverse event",
                    adverse_events=[{"participant_id": "P999"}])
    #save the withdrawal and anonymise the name and cancel 1 future visit
    def test_anonymise_and_cancel(self):
        count = self.people.withdraw_participant(**self.args)
        self.assertEqual(count, 1)
        self.assertEqual(self.person["status"], "Withdrawn")
        self.assertEqual(self.person["withdrawal_reason"], "participant choice")
        self.assertEqual(self.person["withdrawal_date"], "2026-12-20")
        self.assertFalse(self.person["keep_data"])
        self.assertEqual(self.person["name"], "Anonymised")
        self.assertEqual([visit["status"] for visit in self.visits],
                         ["Cancelled", "Scheduled", "Scheduled", "Completed"])
    #a matching event allows withdrawal and keep_data=True preserves the name
    def test_matching_event_and_retention_choice(self):
        self.args.update(reason="adverse event", keep_data=True,
                         adverse_events=[{"participant_id": self.pid}])
        self.people.withdraw_participant(**self.args)
        self.assertTrue(self.person["keep_data"])
        self.assertEqual(self.person["name"], "Alex Reed")
    # the death rule sets keep_data to value true even when false was requested
    def test_death_requires_retention(self):
        self.args.update(reason="death", keep_data=False)
        self.people.withdraw_participant(**self.args)
        self.assertTrue(self.person["keep_data"])
        self.assertEqual(self.person["name"], "Alex Reed")
