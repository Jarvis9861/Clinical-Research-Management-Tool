from copy import deepcopy
from so259.test.p8_fixture import CodeFixture

class ParticipantCodePartitions(CodeFixture):
    #every rejected case must give the expected error and leave the record un modified
    def reject(self, reason, today="2026-12-31"):
        before = deepcopy(self.person)
        with self.assertRaisesRegex(ValueError, reason):
            self.issue(today)
        self.assertEqual(self.person, before)
    #a valid participant gets the expected code and its saved
    def test_example_stored(self):
        self.assertEqual(self.issue(), "S001-LEI-P004-C")
        self.assertEqual(self.person["participant_code"], "S001-LEI-P004-C")
    #someone who already has a code keeps it after changing age band
    def test_existing_code_survives_band_change(self):
        self.person["date_of_birth"] = "1995-12-31"
        self.assertEqual(self.issue("2026-12-30"), "S001-LEI-P004-B")
        self.assertEqual(self.issue("2026-12-31"), "S001-LEI-P004-B")
    #an unknown participant ID cannot recieve a code
    def test_unknown_participant(self):
        with self.assertRaisesRegex(ValueError, "Participant not found"):
            self.people.generate_participant_code("P999", "2026-12-31")
    #each of the non enrolled statuses below prevents issuing a code
    def test_non_enrolled_statuses(self):
        for status in ("Registered", "Withdrawn", "Completed"):
            with self.subTest(status=status):
                self.person["status"] = status
                self.reject("Only enrolled")
    #a participant without a site cannot recieve a code
    def test_missing_site(self):
        del self.person["site_name"]
        self.reject("must have a site")
    # a participant without a study ID cannot recieve a code
    def test_missing_study(self):
        del self.person["study_id"]
        self.reject("study ID")
    #any spaces and punctuation are skipped and the example gives STM
    def test_site_prefix_uses_letters(self):
        self.person["site_name"] = "St. Mary's"
        self.assertEqual(self.issue(), "S001-STM-P004-C")
    #A2 has only a single letter so it cant give a 3 letter prefix
    def test_site_too_short(self):
        self.person["site_name"] = "A2"
        self.reject("three-letter prefix")
    #an issue date that doesnt exist is rejected
    def test_invalid_date(self):
        self.reject("Dates must be valid", "2026-02-30")
    #a code cant be issued before the participant was born
    def test_birth_after_issue_date(self):
        self.reject("Invalid date", "1989-01-01")
