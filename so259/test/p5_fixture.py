#created fixture file so that i could create a sample study and participants so that i didnt have to repeat it for each test. only applies from user story p4 to p9. p1 to p3 are exempt from this.
import unittest

from source.participant_manager import ParticipantManager
from source.study_manager import StudyManager


class AllocationFixture(unittest.TestCase):
    def setUp(self):
        self.studies = StudyManager()
        self.sid = self.studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 100)
        self.people = ParticipantManager(self.studies)

    def arm(self, name, ratio):
        self.studies.add_study_arm(self.sid, name, ratio)

    def participant(self, status="Enrolled"):
        pid = f"P{len(self.people.participants) + 1:03d}"
        self.people.participants.append({
            "participant_id": pid, "status": status, "study_id": self.sid,
        })
        return pid

    def allocate_next(self):
        return self.people.randomise_participant(self.participant())
