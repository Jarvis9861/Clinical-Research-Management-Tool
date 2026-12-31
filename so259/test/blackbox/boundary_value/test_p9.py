from so259.test.p9_fixture import SearchFixture

class SearchBoundaries(SearchFixture):
    def test_zero(self):
        self.assertEqual(self.search(low=0, high=0), ["P002"])

    def test_120(self):
        self.assertEqual(self.search(low=120, high=120), ["P999"])

    def test_outside_valid_domain(self):
        for bound in ("low", "high"):
            for value in (-1, 121):
                with self.subTest(bound=bound, value=value):
                    with self.assertRaisesRegex(ValueError, "0 to 120"):
                        self.search(**{bound: value})

    def test_reversed(self):
        with self.assertRaisesRegex(ValueError, "Minimum age"):
            self.search(low=31, high=30)

    def test_day_before_birthday(self):
        self.assertEqual(self.search(study="S001", low=30, high=30, today="2026-12-30"), [])

    def test_on_birthday(self):
        self.assertEqual(self.search(low=30, high=30), ["P003", "P1000"])
