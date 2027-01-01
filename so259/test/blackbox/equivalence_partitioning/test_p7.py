from copy import deepcopy
from so259.test.p7_fixture import ReconsentFixture

class ReconsentPartitions(ReconsentFixture):
    #vlaid re consent adds version 2.0 and keeps the earlier signing
    def test_preserves_original_signing(self):
        original = deepcopy(self.person["consents"])
        self.sign()
        self.assertEqual(self.person["consents"][:-1], original)
        self.assertEqual(self.person["consents"][-1]["version"], "2.0")
    #a withdrawn participant cant re-consent
    def test_withdrawn(self):
        self.person["status"] = "Withdrawn"
        self.reject_signing("Only enrolled")
    #signing a old version is rejected
    def test_wrong_version(self):
        self.reject_signing("current study form", version="1.0")
    #signing the current version another time is rejected
    def test_already_signed(self):
        self.sign()
        self.reject_signing("already signed")
    #an earlier signature for another study does not work
    def test_other_study_signing_only(self):
        self.person["consents"][0]["study_id"] = "S999"
        self.reject_signing("No consent to an earlier form")
    #a signing date that doesnt exist is rejected
    def test_invalid_date(self):
        self.reject_signing("Invalid re-consent date", signed="2027-01-32")
    #re consent is rejected when the study has no form update
    def test_no_update_information(self):
        del self.study["consent_updated_on"]
        self.reject_signing("No form update")
    #reusing a older version for a form update is rejected. the failed update should leave the study un modified.
    def test_reusing_version_fails_without_change(self):
        before = deepcopy(self.study)
        with self.assertRaisesRegex(ValueError, "already been used"):
            self.studies.update_consent_form(self.sid, "1.0", "2027-01-15")
        self.assertEqual(self.study, before)