from so259.test.p4_fixture import EnrolmentFixture


class EnrolmentBoundaries(EnrolmentFixture):
    def test_day_before_study_starts(self):
        self.reject("Study has not started", today="2026-12-25")

    def test_on_start_date_and_last_site_place(self):
        self.assertEqual(self.enrol(), self.sid)
        record = self.people.find_participant(self.pid)
        self.assertEqual(record["status"], "Enrolled")
        self.assertEqual(record["site_name"], "Central")
        self.assertEqual(record["study_id"], self.sid)
        self.assertEqual(record["enrolment_date"], self.today)

    def test_full_site_with_space_in_study(self):
        self.enrol()
        self.reject("Site has reached capacity", pid=self.register("Blair"))

    def test_last_study_place(self):
        self.enrol()
        self.assertEqual(self.enrol(self.register("Blair"), site="West"), self.sid)

    def test_full_study_with_space_at_site(self):
        self.enrol()
        self.enrol(self.register("Blair"), site="West")
        self.reject("Study recruitment target", pid=self.register("Casey"), site="West")
