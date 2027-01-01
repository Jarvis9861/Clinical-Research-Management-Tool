from so259.test.p4_fixture import EnrolmentFixture


class EnrolmentBoundaries(EnrolmentFixture):
    #test checks that enrollement 1 day before study has begun is not accepted
    def test_day_before_study_starts(self):
        self.reject("Study has not started", today="2026-12-25")
    #test checks that a participant can take the last place on the day it opens
    def test_on_start_date_and_last_site_place(self):
        self.assertEqual(self.enrol(), self.sid)
        record = self.people.find_participant(self.pid)
        self.assertEqual(record["status"], "Enrolled")
        self.assertEqual(record["site_name"], "Central")
        self.assertEqual(record["study_id"], self.sid)
        self.assertEqual(record["enrolment_date"], self.today)
    #test ensures that once the site is full the next participant must be rejected
    def test_full_site_with_space_in_study(self):
        self.enrol()
        self.reject("Site has reached capacity", pid=self.register("Blair"))
    #test checks that the last place in the study can still be filled
    def test_last_study_place(self):
        self.enrol()
        self.assertEqual(self.enrol(self.register("Blair"), site="West"), self.sid)
    #test checks that once a study is full a site with spaces available must reject the enrollment
    def test_full_study_with_space_at_site(self):
        self.enrol()
        self.enrol(self.register("Blair"), site="West")
        self.reject("Study recruitment target", pid=self.register("Casey"), site="West")
