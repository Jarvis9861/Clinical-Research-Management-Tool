from copy import deepcopy
from so259.test.p8_fixture import CodeFixture

class ParticipantCodePartitions(CodeFixture):
    def reject(self, reason, today="2026-12-31"):
        before = deepcopy(self.person)
        with self.assertRaisesRegex(ValueError, reason):
            self.issue(today)
        self.assertEqual(self.person, before)

    def test_example_stored(self):
        self.assertEqual(self.issue(), "S001-LEI-P004-C")
        self.assertEqual(self.person["participant_code"], "S001-LEI-P004-C")

    def test_existing_code_survives_band_change(self):
        self.person["date_of_birth"] = "1995-12-31"
        self.assertEqual(self.issue("2026-12-30"), "S001-LEI-P004-B")
        self.assertEqual(self.issue("2026-12-31"), "S001-LEI-P004-B")

    def test_unknown_participant(self):
        with self.assertRaisesRegex(ValueError, "Participant not found"):
            self.people.generate_participant_code("P999", "2026-12-31")

    def test_non_enrolled_statuses(self):
        for status in ("Registered", "Withdrawn", "Completed"):
            with self.subTest(status=status):
                self.person["status"] = status
                self.reject("Only enrolled")

    def test_missing_site(self):
        del self.person["site_name"]
        self.reject("must have a site")

    def test_missing_study(self):
        del self.person["study_id"]
        self.reject("study ID")

    def test_site_prefix_uses_letters(self):
        self.person["site_name"] = "St. Mary's"
        self.assertEqual(self.issue(), "S001-STM-P004-C")

    def test_site_too_short(self):
        self.person["site_name"] = "A2"
        self.reject("three-letter prefix")

    def test_invalid_date(self):
        self.reject("Dates must be valid", "2026-02-30")

    def test_birth_after_issue_date(self):
        self.reject("Invalid date", "1989-01-01")
