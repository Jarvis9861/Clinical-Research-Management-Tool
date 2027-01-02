import unittest
from source.participant_manager import ParticipantManager
from source.study_manager import StudyManager
# P3: Record consent - symbolic execution tests
# V = submitted version; D = today minus signing date in days; W = witness

# path 1: participant ID is unknown -> error
# path 2: study ID is unknown -> error
# path 3: participant has withdrawn -> error
# path 4: V is blank -> missing version error
# path 5: V is 1.0 and the study uses 2.0 -> version error
# path 6: signing date is 30 th February -> date error
# path 7: D = 31 exceeds the 30-day limit -> expired consent error
# path 8: W is blank -> missing witness error
# path 9: W matches the participant after removing spaces and ignoring case -> self-witness error
# path 10: D = 1 and consent is valid -> save once, skip the identical repeat
class TestConsent(unittest.TestCase):

    #path 1 - participant ID is unknown produces error
    def test_path_1(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = "S999"
        pid = "P999"
        with self.assertRaises(ValueError):
            people.record_consent(pid, sid, '2.0', '2026-12-25', 'Jo', "2026-12-26")

    #path 2 - study ID is unknown produces error
    def test_path_2(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = "S999"
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        with self.assertRaises(ValueError):
            people.record_consent(pid, sid, '2.0', '2026-12-25', 'Jo', "2026-12-26")

    #path 3 - participant has withdrawn produces error
    def test_path_3(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        studies.find_study(sid)["consent_version"] = "2.0"
        people.find_participant(pid)["status"] = "Withdrawn"
        with self.assertRaises(ValueError):
            people.record_consent(pid, sid, '2.0', '2026-12-25', 'Jo', "2026-12-26")

    #path 4 - V is blank generate missing version error
    def test_path_4(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        studies.find_study(sid)["consent_version"] = "2.0"
        with self.assertRaises(ValueError):
            people.record_consent(pid, sid, ' ', '2026-12-25', 'Jo', "2026-12-26")

    #path 5 - V is 1.0 and the study uses 2.0 generate version error
    def test_path_5(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        studies.find_study(sid)["consent_version"] = "2.0"
        with self.assertRaises(ValueError):
            people.record_consent(pid, sid, '1.0', '2026-12-25', 'Jo', "2026-12-26")

    #path 6 - signing date is 30 th February which causes date error
    def test_path_6(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        studies.find_study(sid)["consent_version"] = "2.0"
        with self.assertRaises(ValueError):
            people.record_consent(pid, sid, '2.0', '2026-02-30', 'Jo', "2026-12-26")

    #path 7 - D = 31 which exceeds the 30-day limit and causes expired consent error
    def test_path_7(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        studies.find_study(sid)["consent_version"] = "2.0"
        with self.assertRaises(ValueError):
            people.record_consent(pid, sid, '2.0', '2026-11-25', 'Jo', "2026-12-26")

    #path 8 - W is blank causing missing witness error
    def test_path_8(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        studies.find_study(sid)["consent_version"] = "2.0"
        with self.assertRaises(ValueError):
            people.record_consent(pid, sid, '2.0', '2026-12-25', ' ', "2026-12-26")

    #path 9 - W matches the participant after removing spaces and ignoring case rules causing self-witness error
    def test_path_9(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        studies.find_study(sid)["consent_version"] = "2.0"
        with self.assertRaises(ValueError):
            people.record_consent(pid, sid, '2.0', '2026-12-25', ' ALEX  reed ', "2026-12-26")

    #path 10 - D = 1 and consent is valid so save once and skip the identical repeat
    def test_path_10(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        studies.find_study(sid)["consent_version"] = "2.0"
        people.record_consent(pid, sid, '2.0', '2026-12-25', 'Jo', "2026-12-26")
        people.record_consent(pid, sid, '2.0', '2026-12-25', 'Jo', "2026-12-26")
        history = people.find_participant(pid)["consents"]
        self.assertEqual(history, [{"study_id": sid, "version": "2.0",
                                    "consent_date": "2026-12-25", "witness_name": "Jo"}])

if __name__ == "__main__":
    unittest.main()
