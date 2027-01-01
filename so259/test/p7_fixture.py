#created fixture file so that i could create a sample study and participants so that i didnt have to repeat it for each test. only applies from user story p4 to p9. p1 to p3 are exempt from this.
from copy import deepcopy
from so259.test.p4_fixture import EnrolmentFixture

class ReconsentFixture(EnrolmentFixture):
    def setUp(self):
        super().setUp()
        self.enrol()
        self.person = self.people.find_participant(self.pid)
        self.studies.update_consent_form(self.sid, "2.0", "2026-12-28")

    def sign(self, signed="2027-01-15", version="2.0"):
        return self.people.reconsent_participant(self.pid, version, signed, "2027-01-15")

    def reject_signing(self, reason, **changes):
        before = deepcopy(self.person)
        with self.assertRaisesRegex(ValueError, reason):
            self.sign(**changes)
        self.assertEqual(self.person, before)
