from so259.test.p7_fixture import ReconsentFixture


class ReconsentDates(ReconsentFixture):
    def test_before_update(self):
        self.reject_signing("between", signed="2026-12-27")

    def test_on_update(self):
        self.assertEqual(self.sign("2026-12-28"), "On time")

    def test_day_fourteen(self):
        self.assertEqual(self.sign("2027-01-11"), "On time")

    def test_day_fifteen(self):
        self.assertEqual(self.sign("2027-01-12"), "Late")
        self.assertEqual(self.person["consents"][-1]["timeliness"], "Late")

    def test_today(self):
        self.assertEqual(self.sign(), "Late")

    def test_tomorrow(self):
        self.reject_signing("between", signed="2027-01-16")
