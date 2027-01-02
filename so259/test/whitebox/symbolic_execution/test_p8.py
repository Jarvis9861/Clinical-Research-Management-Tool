import unittest
from source.participant_manager import ParticipantManager
# P8: Generate participant code - symbolic execution tests
# A = completed years; prefix = first three letters of site, uppercased.

# path 1: participant ID is unknown -> error
# path 2: participant is Registered -> enrolment required
# path 3: site name is blank -> site error
# path 4: study ID is missing -> study error
# path 5: site A-1 has one letter -> prefix error
# path 6: code already issued at age 30 -> return it again on the 31 st birthday
# path 7: issue date is 30 th February -> date error
# path 8: issue date is before birth -> date error
# path 9: A <= 17, choose 17 -> band A
# path 10: 17 < A <= 30, choose 30 -> band B
# path 11: 30 < A <= 45, choose 31 -> band C
# path 12: 45 < A <= 60, choose 46 -> band D
# path 13: 60 < A <= 75, choose 61 -> band E
# path 14: A > 75, choose 76 -> band F
class TestParticipantCode(unittest.TestCase):

    # path 1 - participant ID is unknown throws error
    def test_path_1(self):
        people = ParticipantManager(None)
        pid = "P999"
        with self.assertRaises(ValueError):
            people.generate_participant_code(pid, "2026-12-26")

    #path 2 - participant is Registered therefore enrolment required
    def test_path_2(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        with self.assertRaises(ValueError):
            people.generate_participant_code(pid, "2026-12-26")

    #path 3 - site name is blank causes site error
    def test_path_3(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id="S001", site_name=" Le-i2cester ")
        person["site_name"] = " "
        with self.assertRaises(ValueError):
            people.generate_participant_code(pid, "2026-12-26")

    #path 4 - study ID is missing causes study error
    def test_path_4(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id="S001", site_name=" Le-i2cester ")
        person["study_id"] = ""
        with self.assertRaises(ValueError):
            people.generate_participant_code(pid, "2026-12-26")

    #path 5 - site A-1 has one letter throws prefix error
    def test_path_5(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id="S001", site_name=" Le-i2cester ")
        person["site_name"] = "A-1"
        with self.assertRaises(ValueError):
            people.generate_participant_code(pid, "2026-12-26")

    #path 6 - code already issued at age 30 so return it again on the 31st birthday
    def test_path_6(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id="S001", site_name=" Le-i2cester ")
        self.assertEqual(people.generate_participant_code(pid, "2026-12-26"), "S001-LEI-P001-B")
        self.assertEqual(people.generate_participant_code(pid, "2026-12-27"), "S001-LEI-P001-B")
        self.assertEqual(person["participant_code"], "S001-LEI-P001-B")

    #path 7 - issue date is 30 th February which causes date error
    def test_path_7(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id="S001", site_name=" Le-i2cester ")
        with self.assertRaises(ValueError):
            people.generate_participant_code(pid, "2026-02-30")

    #path 8 - issue date is before birth which throws date error
    def test_path_8(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id="S001", site_name=" Le-i2cester ")
        with self.assertRaises(ValueError):
            people.generate_participant_code(pid, "1995-12-26")

    #path 9 - A <= 17, choose 17 -> band A
    def test_path_9(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "2008-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id="S001", site_name=" Le-i2cester ")
        self.assertEqual(people.generate_participant_code(pid, "2026-12-26"), "S001-LEI-P001-A")
        self.assertEqual(person["participant_code"], "S001-LEI-P001-A")

    #path 10 - 17 < A <= 30, choose 30 -> band B
    def test_path_10(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1995-12-27", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id="S001", site_name=" Le-i2cester ")
        self.assertEqual(people.generate_participant_code(pid, "2026-12-26"), "S001-LEI-P001-B")
        self.assertEqual(person["participant_code"], "S001-LEI-P001-B")

    #path 11 - 30 < A <= 45, choose 31 -> band C
    def test_path_11(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1995-12-26", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id="S001", site_name=" Le-i2cester ")
        self.assertEqual(people.generate_participant_code(pid, "2026-12-26"), "S001-LEI-P001-C")
        self.assertEqual(person["participant_code"], "S001-LEI-P001-C")

    #path 12 - 45 < A <= 60, choose 46 -> band D
    def test_path_12(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1980-12-26", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id="S001", site_name=" Le-i2cester ")
        self.assertEqual(people.generate_participant_code(pid, "2026-12-26"), "S001-LEI-P001-D")
        self.assertEqual(person["participant_code"], "S001-LEI-P001-D")

    #path 13 - 60 < A <= 75, choose 61 -> band E
    def test_path_13(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1965-12-26", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id="S001", site_name=" Le-i2cester ")
        self.assertEqual(people.generate_participant_code(pid, "2026-12-26"), "S001-LEI-P001-E")
        self.assertEqual(person["participant_code"], "S001-LEI-P001-E")

    #path 14 - A > 75, choose 76 -> band F
    def test_path_14(self):
        people = ParticipantManager(None)
        pid = people.register_participant("Alex Reed", "1950-12-26", "F", [], "2026-12-26")
        person = people.find_participant(pid)
        person.update(status="Enrolled", study_id="S001", site_name=" Le-i2cester ")
        self.assertEqual(people.generate_participant_code(pid, "2026-12-26"), "S001-LEI-P001-F")
        self.assertEqual(person["participant_code"], "S001-LEI-P001-F")

if __name__ == "__main__":
    unittest.main()
