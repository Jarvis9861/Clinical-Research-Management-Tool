from so259.test.p6_fixture import WithdrawalFixture

class WithdrawalPartitions(WithdrawalFixture):
    #choosing to remove data hides the name and keeps the ID
    def test_anonymise_name(self):
        self.withdraw(keep_data=False)
        self.assertEqual(self.person["name"], "Anonymised")
        self.assertEqual(self.person["participant_id"], self.pid)
    #withdrawal due to death keeps the name even if keep_data is False
    def test_death_overrides_choice(self):
        self.withdraw(reason="death", keep_data=False)
        self.assertTrue(self.person["keep_data"])
        self.assertEqual(self.person["name"], "Alex")
    #keeping data preserves the name and records the withdrawal reason
    def test_preserve_data(self):
        self.withdraw(reason="investigator decision")
        self.assertEqual(self.person["withdrawal_reason"], "investigator decision")
        self.assertEqual(self.person["name"], "Alex")
    #lost to follow up is accepted and status becomes withdrawn
    def test_lost_to_follow_up(self):
        self.withdraw(reason="lost to follow-up")
        self.assertEqual(self.person["status"], "Withdrawn")
    #the participants own event allows this withdrawal reason
    def test_own_event(self):
        self.events.append(dict(event_id="AE001", participant_id=self.pid))
        self.withdraw(reason="adverse event")
        self.assertEqual(self.person["withdrawal_reason"], "adverse event")
    #another particiapnts event cannot be used
    def test_other_event_only(self):
        self.events.append(dict(event_id="AE001", participant_id="P999"))
        self.reject("No adverse event", reason="adverse event")
    #the adverse event reason is rejected when there are no events
    def test_no_events(self):
        self.reject("No adverse event", reason="adverse event")
    #a reason outside the list is rejected
    def test_invalid_reason(self):
        self.reject("Unknown withdrawal reason", reason="other")
    #an unknown participants id is rejected
    def test_missing_participant(self):
        self.reject("Participant not found", participant_id="P999")
    #each of the non enrolled statuses prevents a withdrawal
    def test_ineligible_statuses(self):
        for status in ("Registered", "Completed", "Withdrawn"):
            with self.subTest(status=status):
                self.person["status"] = status
                self.reject("Only enrolled")
    #a withdrawal date that doesnt exist is rejected
    def test_invalid_date(self):
        self.reject("Dates must be valid", withdrawal_date="2026-11-31")
    #vary who owns the visit and whether its scheduled
    def test_visit_selection_and_repeat(self):
        for pid, status in [(self.pid, "Completed"), (self.pid, "Missed"),("P999", "Scheduled"), (self.pid, "Scheduled")]:
                self.visits.append(dict(participant_id=pid, status=status, scheduled_date="2027-01-02"))
        #only this participant scheduled visit should be cancelled
        self.assertEqual(self.withdraw(), 1)
        self.assertEqual([v["status"] for v in self.visits],
                         ["Completed", "Missed", "Scheduled", "Cancelled"])
        #a second withdrawal is only rejected because the participant is already withdrawn
        self.reject("Only enrolled")
