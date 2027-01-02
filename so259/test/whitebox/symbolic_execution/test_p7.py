import unittest
from source.participant_manager import ParticipantManager
from source.study_manager import StudyManager
# P7: Re-consent participant - symbolic execution tests
# V = requested form version; D = signing date minus update date in days.
# One earlier signature initially; two records on the duplicate check.

# path 1: participant ID is unknown -> error
# path 2: participant is Registered -> enrolment required
# path 3: enrolled study is missing -> study error
# path 4: V = 1.0 but the study uses 2.0 -> version error
# path 5: the form has no update date -> update error
# path 6: participant has already signed the current version -> duplicate error
# path 7: earlier signature belongs to another study -> earlier consent missing
# path 8: signing date is 32 nd December -> date error
# path 9: signing date has no dashes -> format error
# path 10: signing is before the update or after today -> reject each date
# path 11: D = 14 -> save and return On time
# path 12: D = 15 -> save and return Late
class TestReconsent(unittest.TestCase):

    #path 1 - participant ID is unknown throws error
    def test_path_1(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = "S999"
        pid = "P999"
        with self.assertRaises(ValueError):
            people.reconsent_participant(pid, '2.0', '2026-12-15', "2026-12-26")

    #path 2 - participant is Registered means enrolment is required
    def test_path_2(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        with self.assertRaises(ValueError):
            people.reconsent_participant(pid, '2.0', '2026-12-15', "2026-12-26")

    #path 3 - enrolled study is missing throws study error
    def test_path_3(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = "S999"
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id=sid)
        with self.assertRaises(ValueError):
            people.reconsent_participant(pid, '2.0', '2026-12-15', "2026-12-26")

    #path 4 - V = 1.0 but the study uses 2.0 causes version error
    def test_path_4(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id=sid)
        study = studies.find_study(sid)
        study["consent_version"] = "2.0"
        with self.assertRaises(ValueError):
            people.reconsent_participant(pid, '1.0', '2026-12-15', "2026-12-26")

    #path 5 - the form has no update date throws update error
    def test_path_5(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id=sid)
        study = studies.find_study(sid)
        study["consent_version"] = "2.0"
        with self.assertRaises(ValueError):
            people.reconsent_participant(pid, '2.0', '2026-12-15', "2026-12-26")

    #path 6 - participant has already signed the current version which throws duplicate error
    def test_path_6(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id=sid)
        study = studies.find_study(sid)
        study["consent_version"] = "2.0"
        study["consent_updated_on"] = "2026-12-01"
        study["retired_consent_versions"] = ["1.0"]
        old = {"version": "1.0", "study_id": sid}
        person["consents"] = [old]
        people.reconsent_participant(pid, '2.0', '2026-12-15', "2026-12-26")
        with self.assertRaises(ValueError):
            people.reconsent_participant(pid, '2.0', '2026-12-15', "2026-12-26")

    #path 7 - earlier signature belongs to another study means earlier consent missing
    def test_path_7(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id=sid)
        study = studies.find_study(sid)
        study["consent_version"] = "2.0"
        study["consent_updated_on"] = "2026-12-01"
        study["retired_consent_versions"] = ["1.0"]
        old = {"version": "1.0", "study_id": "S999"}
        person["consents"] = [old]
        with self.assertRaises(ValueError):
            people.reconsent_participant(pid, '2.0', '2026-12-15', "2026-12-26")

    #path 8 - signing date is 32 nd December causes date error
    def test_path_8(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id=sid)
        study = studies.find_study(sid)
        study["consent_version"] = "2.0"
        study["consent_updated_on"] = "2026-12-01"
        study["retired_consent_versions"] = ["1.0"]
        old = {"version": "1.0", "study_id": sid}
        person["consents"] = [old]
        with self.assertRaises(ValueError):
            people.reconsent_participant(pid, '2.0', '2026-12-32', "2026-12-26")

    #path 9 - signing date has no dashes throws format error
    def test_path_9(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id=sid)
        study = studies.find_study(sid)
        study["consent_version"] = "2.0"
        study["consent_updated_on"] = "2026-12-01"
        study["retired_consent_versions"] = ["1.0"]
        old = {"version": "1.0", "study_id": sid}
        person["consents"] = [old]
        with self.assertRaises(ValueError):
            people.reconsent_participant(pid, '2.0', '20261215', "2026-12-26")

    #path 10 - signing is before the update or after today so reject each date
    def test_path_10(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id=sid)
        study = studies.find_study(sid)
        study["consent_version"] = "2.0"
        study["consent_updated_on"] = "2026-12-01"
        study["retired_consent_versions"] = ["1.0"]
        old = {"version": "1.0", "study_id": sid}
        person["consents"] = [old]
        with self.assertRaises(ValueError):
            people.reconsent_participant(pid, '2.0', '2026-11-30', "2026-12-26")
        with self.assertRaises(ValueError):
            people.reconsent_participant(pid, '2.0', '2026-12-27', "2026-12-26")

    #path 11 - D = 14 so save and return On time
    def test_path_11(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id=sid)
        study = studies.find_study(sid)
        study["consent_version"] = "2.0"
        study["consent_updated_on"] = "2026-12-01"
        study["retired_consent_versions"] = ["1.0"]
        old = {"version": "1.0", "study_id": sid}
        person["consents"] = [old]
        self.assertEqual(people.reconsent_participant(pid, '2.0', '2026-12-15', "2026-12-26"), 'On time')
        self.assertEqual(person["consents"], [old, {
            "study_id": sid, "version": "2.0",
            "consent_date": '2026-12-15', "timeliness": 'On time',
        }])

    #path 12 - D = 15 so save and return Late
    def test_path_12(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id=sid)
        study = studies.find_study(sid)
        study["consent_version"] = "2.0"
        study["consent_updated_on"] = "2026-12-01"
        study["retired_consent_versions"] = ["1.0"]
        old = {"version": "1.0", "study_id": sid}
        person["consents"] = [old]
        self.assertEqual(people.reconsent_participant(pid, '2.0', '2026-12-16', "2026-12-26"), 'Late')
        self.assertEqual(person["consents"], [old, {
            "study_id": sid, "version": "2.0",
            "consent_date": '2026-12-16', "timeliness": 'Late',
        }])

if __name__ == "__main__":
    unittest.main()
