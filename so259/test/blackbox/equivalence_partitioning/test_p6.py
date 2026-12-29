from so259.test.p6_fixture import WithdrawalFixture

class WithdrawalPartitions(WithdrawalFixture):
    def test_anonymise_name(self):
        self.withdraw(keep_data=False)
        self.assertEqual(self.person["name"], "Anonymised")
        self.assertEqual(self.person["participant_id"], self.pid)

    def test_death_overrides_choice(self):
        self.withdraw(reason="death", keep_data=False)
        self.assertTrue(self.person["keep_data"])
        self.assertEqual(self.person["name"], "Alex")

    def test_preserve_data(self):
        self.withdraw(reason="investigator decision")
        self.assertEqual(self.person["withdrawal_reason"], "investigator decision")
        self.assertEqual(self.person["name"], "Alex")

    def test_lost_to_follow_up(self):
        self.withdraw(reason="lost to follow-up")
        self.assertEqual(self.person["status"], "Withdrawn")

    def test_own_event(self):
        self.events.append(dict(event_id="AE001", participant_id=self.pid))
        self.withdraw(reason="adverse event")
        self.assertEqual(self.person["withdrawal_reason"], "adverse event")

    def test_other_event_only(self):
        self.events.append(dict(event_id="AE001", participant_id="P999"))
        self.reject("No adverse event", reason="adverse event")

    def test_no_events(self):
        self.reject("No adverse event", reason="adverse event")

    def test_invalid_reason(self):
        self.reject("Unknown withdrawal reason", reason="other")

    def test_missing_participant(self):
        self.reject("Participant not found", participant_id="P999")

    def test_ineligible_statuses(self):
        for status in ("Registered", "Completed", "Withdrawn"):
            with self.subTest(status=status):
                self.person["status"] = status
                self.reject("Only enrolled")

    def test_invalid_date(self):
        self.reject("Dates must be valid", withdrawal_date="2026-11-31")

    def test_visit_selection_and_repeat(self):
        for pid, status in [(self.pid, "Completed"), (self.pid, "Missed"),("P999", "Scheduled"), (self.pid, "Scheduled")]:
                self.visits.append(dict(participant_id=pid, status=status, scheduled_date="2027-01-02"))
        self.assertEqual(self.withdraw(), 1)
        self.assertEqual([v["status"] for v in self.visits],
                         ["Completed", "Missed", "Scheduled", "Cancelled"])
        self.reject("Only enrolled")
