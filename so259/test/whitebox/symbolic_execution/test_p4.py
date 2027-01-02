import unittest
from source.participant_manager import ParticipantManager
from source.study_manager import StudyManager
# P4: Enrol participant - symbolic execution tests
# E = enrolled count for this study; S = enrolled count for chosen site.

# path 1: screening reports a withdrawn participant -> enrolment error
# path 2: registered participant already has a study ID -> existing record error
# path 3: today is before the study start date -> start date error
# path 4: only version 1.0 is signed and 2.0 is required -> consent error
# path 5: site West is absent from the study -> site error
# path 6: E = 1 and target = 1 -> study is full
# path 7: E = 1 < 5 but S = 1 equals site capacity -> site is full
# path 8: E = 0 < 5 and S = 0 < 3 -> enrol at Central and return the study ID
class TestEnrolment(unittest.TestCase):

    #path 1 - screening reports a withdrawn participant causing enrolment error
    def test_path_1(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        studies.set_eligibility_criteria(sid, 18, 65, "Any", [])
        study = studies.find_study(sid)
        study["status"] = "Recruiting"
        person = people.find_participant(pid)
        person["status"] = "Withdrawn"
        with self.assertRaises(ValueError):
            people.enrol_participant(pid, sid, 'Central', "2026-12-26")

    #path 2 - registered participant already has a study ID causing existing record error
    def test_path_2(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        studies.set_eligibility_criteria(sid, 18, 65, "Any", [])
        study = studies.find_study(sid)
        study["status"] = "Recruiting"
        person = people.find_participant(pid)
        person["study_id"] = "S999"
        with self.assertRaises(ValueError):
            people.enrol_participant(pid, sid, 'Central', "2026-12-26")

    #path 3 - today is before the study start date which causes start date error
    def test_path_3(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        studies.set_eligibility_criteria(sid, 18, 65, "Any", [])
        study = studies.find_study(sid)
        study["status"] = "Recruiting"
        person = people.find_participant(pid)
        study["start_date"] = "2026-12-27"
        with self.assertRaises(ValueError):
            people.enrol_participant(pid, sid, 'Central', "2026-12-26")

    #path 4 - only version 1.0 is signed and 2.0 is required generating a consent error
    def test_path_4(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        studies.set_eligibility_criteria(sid, 18, 65, "Any", [])
        study = studies.find_study(sid)
        study["status"] = "Recruiting"
        person = people.find_participant(pid)
        people.record_consent(pid, sid, "1.0", "2026-12-26", "Jo", "2026-12-26")
        study["consent_version"] = "2.0"
        with self.assertRaises(ValueError):
            people.enrol_participant(pid, sid, 'Central', "2026-12-26")

    #path 5 - site West is absent from the study causing a site error
    def test_path_5(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        studies.set_eligibility_criteria(sid, 18, 65, "Any", [])
        study = studies.find_study(sid)
        study["status"] = "Recruiting"
        person = people.find_participant(pid)
        people.record_consent(pid, sid, "1.0", "2026-12-26", "Jo", "2026-12-26")
        study["sites"] = [{"name": "Central", "capacity": 3}]
        with self.assertRaises(ValueError):
            people.enrol_participant(pid, sid, 'West', "2026-12-26")

    #path 6 - E = 1 and target = 1 meaning study is full
    def test_path_6(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        studies.set_eligibility_criteria(sid, 18, 65, "Any", [])
        study = studies.find_study(sid)
        study["status"] = "Recruiting"
        person = people.find_participant(pid)
        people.record_consent(pid, sid, "1.0", "2026-12-26", "Jo", "2026-12-26")
        study["sites"] = [{"name": "Central", "capacity": 3}]
        study["target_enrolment"] = 1
        other = people.register_participant("Sam Reed", "1995-01-01", "F", [], "2026-12-26")
        people.find_participant(other).update(status="Enrolled", study_id=sid, site_name="Central")
        with self.assertRaises(ValueError):
            people.enrol_participant(pid, sid, 'Central', "2026-12-26")

    #path 7 - E = 1 < 5 but S = 1 equals site capacity so site is full
    def test_path_7(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        studies.set_eligibility_criteria(sid, 18, 65, "Any", [])
        study = studies.find_study(sid)
        study["status"] = "Recruiting"
        person = people.find_participant(pid)
        people.record_consent(pid, sid, "1.0", "2026-12-26", "Jo", "2026-12-26")
        study["sites"] = [{"name": "Central", "capacity": 1}]
        other = people.register_participant("Sam Reed", "1995-01-01", "F", [], "2026-12-26")
        people.find_participant(other).update(status="Enrolled", study_id=sid, site_name="Central")
        with self.assertRaises(ValueError):
            people.enrol_participant(pid, sid, 'Central', "2026-12-26")

    #path 8 - E = 0 < 5 and S = 0 < 3 -> enrol at Central and return the study ID
    def test_path_8(self):
        studies = StudyManager()
        people = ParticipantManager(studies)
        sid = studies.create_study("Demo", 1, "2026-01-01", "2027-01-01", 5)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        studies.set_eligibility_criteria(sid, 18, 65, "Any", [])
        study = studies.find_study(sid)
        study["status"] = "Recruiting"
        person = people.find_participant(pid)
        people.record_consent(pid, sid, "1.0", "2026-12-26", "Jo", "2026-12-26")
        study["sites"] = [{"name": "Central", "capacity": 3}]
        self.assertEqual(people.enrol_participant(pid, sid, ' central ', "2026-12-26"), sid)
        self.assertEqual(person["site_name"], "Central")
        self.assertEqual(person["status"], "Enrolled")
        self.assertEqual(person["enrolment_date"], "2026-12-26")
        self.assertEqual(person["study_id"], sid)

if __name__ == "__main__":
    unittest.main()
