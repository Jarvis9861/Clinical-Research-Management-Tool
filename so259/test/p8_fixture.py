#created fixture file so that i could create a sample study and participants so that i didnt have to repeat it for each test. only applies from user story p4 to p9. p1 to p3 are exempt from this.
import unittest

from source.participant_manager import ParticipantManager


class CodeFixture(unittest.TestCase):
    def setUp(self):
        self.people = ParticipantManager(None)
        self.person = dict(participant_id="P004", name="Alex Reed", status="Enrolled",
                           study_id="S001", site_name="Leicester", date_of_birth="1990-06-01")
        self.people.participants.append(self.person)

    def issue(self, today="2026-12-31"):
        return self.people.generate_participant_code("P004", today)
