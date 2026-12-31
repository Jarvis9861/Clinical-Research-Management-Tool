from so259.test.p8_fixture import CodeFixture


class AgeBandBoundaries(CodeFixture):
    def check_transition(self, birth, before, after):
        self.person["date_of_birth"] = birth
        self.assertEqual(self.issue("2026-06-14"), "S001-LEI-P004-" + before)
        del self.person["participant_code"]
        self.assertEqual(self.issue("2026-06-15"), "S001-LEI-P004-" + after)

    def test_eighteenth_birthday(self):
        self.check_transition("2008-06-15", "A", "B")

    def test_thirty_first_birthday(self):
        self.check_transition("1995-06-15", "B", "C")

    def test_forty_sixth_birthday(self):
        self.check_transition("1980-06-15", "C", "D")

    def test_sixty_first_birthday(self):
        self.check_transition("1965-06-15", "D", "E")

    def test_seventy_sixth_birthday(self):
        self.check_transition("1950-06-15", "E", "F")
