from copy import deepcopy
from so259.test.p5_fixture import AllocationFixture

class AllocationPartitions(AllocationFixture):
    #with a 2-1 ration si allocations should follow a,b,a 2 times
    def test_two_to_one_ratio(self):
        self.arm("A", 2)
        self.arm("B", 1)
        self.assertEqual([self.allocate_next() for _ in range(6)], ["A", "B", "A"] * 2)
    #an unknown participant cannot be allocated a arm
    def test_missing_participant(self):
        with self.assertRaisesRegex(ValueError, "Participant not found"):
            self.people.randomise_participant("P999")
    #the statuses bellow cannot be allocated again
    def test_ineligible_statuses(self):
        self.arm("A", 1)
        for status in ["Registered", "Withdrawn", "Completed"]:
            with self.subTest(status=status):
                pid = self.participant(status)
                with self.assertRaisesRegex(ValueError, "must be enrolled"):
                    self.people.randomise_participant(pid)
                self.assertNotIn("arm_name", self.people.find_participant(pid))
    #a second allocation is rejected and the records remain the same
    def test_repeat_allocation_preserves_record(self):
        self.arm("A", 1)
        pid = self.participant()
        self.people.randomise_participant(pid)
        before = deepcopy(self.people.participants)
        with self.assertRaisesRegex(ValueError, "already has an arm"):
            self.people.randomise_participant(pid)
        self.assertEqual(self.people.participants, before)
    #an allocation within another study should not count towards arm A here
    def test_other_study_does_not_affect_choice(self):
        self.arm("A", 1)
        self.arm("B", 1)
        other = self.people.find_participant(self.participant())
        other.update(study_id="S999", arm_name="A")
        self.assertEqual(self.allocate_next(), "A")
    #a withdrawn participants earlier allocation to A still counts and therefore the next participant should get B
    def test_withdrawn_allocation_still_counts(self):
        self.arm("A", 1)
        self.arm("B", 1)
        previous = self.people.find_participant(self.participant("Withdrawn"))
        previous["arm_name"] = "A"
        self.assertEqual(self.allocate_next(), "B")
    # allocation fails in the participants study cant be found
    def test_missing_study(self):
        pid = self.participant()
        self.people.find_participant(pid)["study_id"] = "S999"
        with self.assertRaisesRegex(ValueError, "study not found"):
            self.people.randomise_participant(pid)
