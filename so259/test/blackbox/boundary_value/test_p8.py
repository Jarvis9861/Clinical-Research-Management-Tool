from so259.test.p8_fixture import CodeFixture


class AgeBandBoundaries(CodeFixture):
    def check_transition(self, birth, before, after):
        self.person["date_of_birth"] = birth
        self.assertEqual(self.issue("2026-06-14"), "S001-LEI-P004-" + before)
        del self.person["participant_code"]
        self.assertEqual(self.issue("2026-06-15"), "S001-LEI-P004-" + after)
    #test checks a new code uses A at 17 and B on their 18th birthday
    def test_eighteenth_birthday(self):
        self.check_transition("2008-06-15", "A", "B")
    #test checks that a new code uses B at age 30 and C on their 31st birthday
    def test_thirty_first_birthday(self):
        self.check_transition("1995-06-15", "B", "C")
    #test checks a new code uses C at age 45 and D on their 46th birthday
    def test_forty_sixth_birthday(self):
        self.check_transition("1980-06-15", "C", "D")
    #test checks that a new code uses D at age 60 and E on their 61st birthday
    def test_sixty_first_birthday(self):
        self.check_transition("1965-06-15", "D", "E")
    #test checks that a new code uses E at age 75 and F on their 76th birthday
    def test_seventy_sixth_birthday(self):
        self.check_transition("1950-06-15", "E", "F")
