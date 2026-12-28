from so259.test.p4_fixture import EnrolmentFixture


class EnrolmentPartitions(EnrolmentFixture):
    def test_no_consent(self):
        del self.people.find_participant(self.pid)["consents"]
        self.reject("Current consent")

    def test_other_study_consent(self):
        self.people.find_participant(self.pid)["consents"][0]["study_id"] = "S999"
        self.reject("Current consent")

    def test_old_version(self):
        self.study["consent_version"] = "2.0"
        self.reject("Current consent")

    def test_consent_after_enrolment_date(self):
        self.people.find_participant(self.pid)["consents"][0]["consent_date"] = "2026-12-27"
        self.reject("Current consent")

    def test_ineligible_age(self):
        self.study["criteria"]["min_age"] = 45
        self.reject("Age outside the eligible range")

    def test_nonrecruiting_study(self):
        self.study["status"] = "Planning"
        self.reject("Study is not recruiting")

    def test_other_site(self):
        self.reject("Site does not belong", site="Remote")

    def test_repeat_enrolment(self):
        self.enrol()
        self.reject("Participant is already enrolled")
