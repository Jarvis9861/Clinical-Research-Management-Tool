from so259.test.p7_fixture import ReconsentFixture


class ReconsentDates(ReconsentFixture):
    #test checks that signing a day before the form update is rejected
    def test_before_update(self):
        self.reject_signing("between", signed="2026-12-27")
    #test checks that signing on the day of the form being updated counts as on time still
    def test_on_update(self):
        self.assertEqual(self.sign("2026-12-28"), "On time")
    #test checks that 14 days after the update it still counts as on time
    def test_day_fourteen(self):
        self.assertEqual(self.sign("2027-01-11"), "On time")
    #test checks that day 15 is the first late day
    def test_day_fifteen(self):
        self.assertEqual(self.sign("2027-01-12"), "Late")
        self.assertEqual(self.person["consents"][-1]["timeliness"], "Late")
    #test checks that siginng today is allowed however the date is 14 days after the update
    def test_today(self):
        self.assertEqual(self.sign(), "Late")
    #test checks that signing a day in the future is not accepted
    def test_tomorrow(self):
        self.reject_signing("between", signed="2027-01-16")
