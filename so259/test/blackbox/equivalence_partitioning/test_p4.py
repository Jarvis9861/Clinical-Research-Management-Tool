from so259.test.p4_fixture import EnrolmentFixture


class EnrolmentPartitions(EnrolmentFixture):
    # a participant with no consent cant enroll
    def test_no_consent(self):
        del self.people.find_participant(self.pid)["consents"]
        self.reject("Current consent")
    # consent for another study cant be used here
    def test_other_study_consent(self):
        self.people.find_participant(self.pid)["consents"][0]["study_id"] = "S999"
        self.reject("Current consent")
    #consent for a old form cant be used to enroll
    def test_old_version(self):
        self.study["consent_version"] = "2.0"
        self.reject("Current consent")
    #consent signed after the enrollment date is rejected
    def test_consent_after_enrolment_date(self):
        self.people.find_participant(self.pid)["consents"][0]["consent_date"] = "2026-12-27"
        self.reject("Current consent")
    #a participant bellow the study's minimum age cannot enroll
    def test_ineligible_age(self):
        self.study["criteria"]["min_age"] = 45
        self.reject("Age outside the eligible range")
    #a study that still in planning cannot enroll participants
    def test_nonrecruiting_study(self):
        self.study["status"] = "Planning"
        self.reject("Study is not recruiting")
    #enrollment is rejected at a site outside the study
    def test_other_site(self):
        self.reject("Site does not belong", site="Remote")
    #an enrolled participant cannot enroll a 2nd time
    def test_repeat_enrolment(self):
        self.enrol()
        self.reject("Participant is already enrolled")
