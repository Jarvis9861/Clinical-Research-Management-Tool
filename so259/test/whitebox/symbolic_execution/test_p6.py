import unittest
from source.participant_manager import ParticipantManager
# P6: Withdraw participant - symbolic execution
# R = normalised reason; K = keep_data; T = withdrawal date; E = enrolment date.

# path 1: participant ID is unknown -> error
# path 2: participant is Registered -> withdrawal rejected
# path 3: R is outside the allowed list -> reason error
# path 4: K is the text 'no' -> retention choice error
# path 5: withdrawal date is 31 st November -> date error
# path 6: withdrawal date can be read but has no dashes -> format error
# path 7: T < E or T > today -> reject each date
# path 8: R is adverse event but the only event is for another person -> event error
# path 9: K is false and R is participant choice -> hide name and cancel one future visit
# path 10: R is adverse event with a matching event and K is true -> keep name
# path 11: R is death and K is false -> keep name under the death rule
class TestWithdrawal(unittest.TestCase):

    #path 1 - participant ID is unknown causes error
    def test_path_1(self):
        people = ParticipantManager(None)
        pid = "P999"
        with self.assertRaises(ValueError):
            people.withdraw_participant(
                pid, 'participant choice', '2026-12-20', False, "2026-12-26",
                visits=[], adverse_events=[],
            )

    #path 2 - participant is Registered causes withdrawal rejected
    def test_path_2(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        with self.assertRaises(ValueError):
            people.withdraw_participant(
                pid, 'participant choice', '2026-12-20', False, "2026-12-26",
                visits=[], adverse_events=[],
            )

    #path 3 - R is outside the allowed list causing reason error
    def test_path_3(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", enrolment_date="2026-12-01")
        with self.assertRaises(ValueError):
            people.withdraw_participant(
                pid, 'other', '2026-12-20', False, "2026-12-26",
                visits=[], adverse_events=[],
            )

    #path 4 - K is the text 'no' therefore causing a retention choice error
    def test_path_4(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", enrolment_date="2026-12-01")
        with self.assertRaises(ValueError):
            people.withdraw_participant(
                pid, 'participant choice', '2026-12-20', "no", "2026-12-26",
                visits=[], adverse_events=[],
            )

    #path 5 - withdrawal date is 31 st November causing date error
    def test_path_5(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", enrolment_date="2026-12-01")
        with self.assertRaises(ValueError):
            people.withdraw_participant(
                pid, 'participant choice', '2026-11-31', False, "2026-12-26",
                visits=[], adverse_events=[],
            )

    #path 6 - withdrawal date can be read but has no dashes causing format error
    def test_path_6(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", enrolment_date="2026-12-01")
        with self.assertRaises(ValueError):
            people.withdraw_participant(
                pid, 'participant choice', '20261220', False, "2026-12-26",
                visits=[], adverse_events=[],
            )

    #path 7 - T < E or T > today means reject each date
    def test_path_7(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", enrolment_date="2026-12-01")
        with self.assertRaises(ValueError):
            people.withdraw_participant(
                pid, 'participant choice', '2026-11-30', False, "2026-12-26",
                visits=[], adverse_events=[],
            )
        with self.assertRaises(ValueError):
            people.withdraw_participant(
                pid, 'participant choice', '2026-12-27', False, "2026-12-26",
                visits=[], adverse_events=[],
            )

    #path 8 - R is adverse event but the only event is for another person causing event error
    def test_path_8(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", enrolment_date="2026-12-01")
        with self.assertRaises(ValueError):
            people.withdraw_participant(
                pid, 'adverse event', '2026-12-20', False, "2026-12-26",
                visits=[], adverse_events=[{"participant_id": "P999"}],
            )

    #path 9 - K is false and R is participant choice so hide name and cancel one future visit
    def test_path_9(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", enrolment_date="2026-12-01")
        visits = [
            {"participant_id": pid, "status": "Scheduled", "scheduled_date": "2026-12-21"},
            {"participant_id": pid, "status": "Scheduled", "scheduled_date": "2026-12-20"},
            {"participant_id": "P999", "status": "Scheduled", "scheduled_date": "2026-12-21"},
            {"participant_id": pid, "status": "Completed", "scheduled_date": "2026-12-19"},
        ]
        count = people.withdraw_participant(
            pid, 'participant choice', '2026-12-20', False, "2026-12-26",
            visits=visits, adverse_events=[],
        )
        self.assertEqual(count, 1)
        self.assertEqual(person["name"], "Anonymised")
        self.assertEqual(person["status"], "Withdrawn")
        self.assertEqual([v["status"] for v in visits],
                         ["Cancelled", "Scheduled", "Scheduled", "Completed"])

    #path 10 - R is adverse event with a matching event and K is true so keep name
    def test_path_10(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", enrolment_date="2026-12-01")
        count = people.withdraw_participant(
            pid, 'adverse event', '2026-12-20', True, "2026-12-26",
            visits=[], adverse_events=[{"participant_id": pid}],
        )
        self.assertTrue(person["keep_data"])
        self.assertEqual(person["name"], "Alex Reed")

    #path 11 - R is death and K is false so keep name under the death rule
    def test_path_11(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", enrolment_date="2026-12-01")
        count = people.withdraw_participant(
            pid, 'death', '2026-12-20', False, "2026-12-26",
            visits=[], adverse_events=[],
        )
        self.assertTrue(person["keep_data"])
        self.assertEqual(person["name"], "Alex Reed")

if __name__ == "__main__":
    unittest.main()
