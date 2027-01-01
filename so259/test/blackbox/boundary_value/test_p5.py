from so259.test.p5_fixture import AllocationFixture


class AllocationBoundaries(AllocationFixture):
    #test checks that with exactly 1 arm the allocation fails and no arm is saved
    def test_zero_arms(self):
        pid = self.participant()
        with self.assertRaisesRegex(ValueError, "no treatment arms"):
            self.people.randomise_participant(pid)
        self.assertNotIn("arm_name", self.people.find_participant(pid))
    #test checks that with 1 arm the participant is assigned to it
    def test_one_arm(self):
        self.arm("Only", 1)
        self.assertEqual(self.allocate_next(), "Only")
    #test checks that at the limit of 4 arms each equal weight arm gets 1 participant
    def test_maximum_four_arms(self):
        for name in ["D", "C", "B", "A"]:
            self.arm(name, 1)
        self.assertEqual([self.allocate_next() for _ in range(4)], ["D", "C", "B", "A"])
    #test checks that a tie picks first and then second catches up and the next tie picks first again
    def test_equal_deficit_and_either_side(self):
        self.arm("First", 1)
        self.arm("Second", 1)
        self.assertEqual([self.allocate_next() for _ in range(3)], ["First", "Second", "First"])
    #test checks that ratios of 1 and 5 give 1 allocation to low and 5 to high
    def test_minimum_and_maximum_ratios(self):
        self.arm("Low", 1)
        self.arm("High", 5)
        results = [self.allocate_next() for _ in range(6)]
        self.assertEqual(results.count("Low"), 1)
        self.assertEqual(results.count("High"), 5)
