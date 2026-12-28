from copy import deepcopy
from so259.test.p5_fixture import AllocationFixture

class AllocationPartitions(AllocationFixture):
    def test_two_to_one_ratio(self):
        self.arm("A", 2)
        self.arm("B", 1)
        self.assertEqual([self.allocate_next() for _ in range(6)], ["A", "B", "A"] * 2)

    def test_missing_participant(self):
        with self.assertRaisesRegex(ValueError, "Participant not found"):
            self.people.randomise_participant("P999")

    def test_ineligible_statuses(self):
        self.arm("A", 1)
        for status in ["Registered", "Withdrawn", "Completed"]:
            with self.subTest(status=status):
                pid = self.participant(status)
                with self.assertRaisesRegex(ValueError, "must be enrolled"):
                    self.people.randomise_participant(pid)
                self.assertNotIn("arm_name", self.people.find_participant(pid))

    def test_repeat_allocation_preserves_record(self):
        self.arm("A", 1)
        pid = self.participant()
        self.people.randomise_participant(pid)
        before = deepcopy(self.people.participants)
        with self.assertRaisesRegex(ValueError, "already has an arm"):
            self.people.randomise_participant(pid)
        self.assertEqual(self.people.participants, before)

    def test_other_study_does_not_affect_choice(self):
        self.arm("A", 1)
        self.arm("B", 1)
        other = self.people.find_participant(self.participant())
        other.update(study_id="S999", arm_name="A")
        self.assertEqual(self.allocate_next(), "A")

    def test_withdrawn_allocation_still_counts(self):
        self.arm("A", 1)
        self.arm("B", 1)
        previous = self.people.find_participant(self.participant("Withdrawn"))
        previous["arm_name"] = "A"
        self.assertEqual(self.allocate_next(), "B")

    def test_missing_study(self):
        pid = self.participant()
        self.people.find_participant(pid)["study_id"] = "S999"
        with self.assertRaisesRegex(ValueError, "study not found"):
            self.people.randomise_participant(pid)
