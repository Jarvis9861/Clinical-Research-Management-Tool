from so259.test.p9_fixture import SearchFixture

class SearchBoundaries(SearchFixture):
    #test checks that searching for age 0 returns a newborn participant
    def test_zero(self):
        self.assertEqual(self.search(low=0, high=0), ["P002"])
    #test checks that searching for age 120 returns a participant at the higher limit
    def test_120(self):
        self.assertEqual(self.search(low=120, high=120), ["P999"])
    #test checks if -1 and 121 works as the age limits. all should fail for the test to pass
    def test_outside_valid_domain(self):
        for bound in ("low", "high"):
            for value in (-1, 121):
                with self.subTest(bound=bound, value=value):
                    with self.assertRaisesRegex(ValueError, "0 to 120"):
                        self.search(**{bound: value})
    #test checks that the search is rejected when the minimum is 1 above the maximum
    def test_reversed(self):
        with self.assertRaisesRegex(ValueError, "Minimum age"):
            self.search(low=31, high=30)
    #test checks that the S001 participant is still 29 and therefore the age-30 search should find noone
    def test_day_before_birthday(self):
        self.assertEqual(self.search(study="S001", low=30, high=30, today="2026-12-30"), [])
    #test checks that both participants turn 30 today so should return both IDs
    def test_on_birthday(self):
        self.assertEqual(self.search(low=30, high=30), ["P003", "P1000"])
