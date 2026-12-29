from so259.test.p6_fixture import WithdrawalFixture


class WithdrawalBoundaries(WithdrawalFixture):
    def test_day_before_enrolment(self):
        self.reject("between enrolment and today", withdrawal_date="2026-12-19")

    def test_on_enrolment(self):
        self.withdraw(withdrawal_date="2026-12-20")
        self.assertEqual(self.person["withdrawal_date"], "2026-12-20")

    def test_today(self):
        self.withdraw(withdrawal_date=self.args["today"])
        self.assertEqual(self.person["status"], "Withdrawn")

    def test_tomorrow(self):
        self.reject("between enrolment and today", withdrawal_date="2026-12-30")

    def test_visit_day_before_on_and_after(self):
        for day in ("26", "27", "28"):
            self.visits.append(dict(participant_id=self.pid, status="Scheduled",
            scheduled_date="2026-12-" + day))
        self.assertEqual(self.withdraw(), 1)
        self.assertEqual([v["status"] for v in self.visits],
        ["Scheduled", "Scheduled", "Cancelled"])
