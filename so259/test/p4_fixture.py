#created fixture file so that i could create a sample study and participants so that i didnt have to repeat it for each test. only applies from user story p4 to p9. p1 to p3 are exempt from this.
import unittest

from copy import deepcopy

from source.study_manager import StudyManager
from source.participant_manager import ParticipantManager


class EnrolmentFixture(unittest.TestCase):
    def setUp(self):
        self.today = "2026-12-26"
        self.studies = StudyManager()
        self.sid = self.studies.create_study("Demo", 1, self.today, "2027-12-26", 2)
        self.studies.set_eligibility_criteria(self.sid, 18, 65, "Any", [])
        self.study = self.studies.find_study(self.sid)
        self.study.update(status="Recruiting", sites=[
            {"name": "Central", "capacity": 1}, {"name": "West", "capacity": 2}
        ])
        self.people = ParticipantManager(self.studies)
        self.pid = self.register("Alex")

    def register(self, name):
        pid = self.people.register_participant(name, "2000-01-01", "F", [], self.today)
        self.people.record_consent(pid, self.sid, "1.0", "2026-12-24", "Jo", self.today)
        return pid

    def enrol(self, pid=None, site="Central", today=None):
        return self.people.enrol_participant(pid or self.pid, self.sid, site, today or self.today)

    def reject(self, reason, **changes):
        before = deepcopy(self.people.participants)
        with self.assertRaisesRegex(ValueError, reason):
            self.enrol(**changes)
        self.assertEqual(self.people.participants, before)
