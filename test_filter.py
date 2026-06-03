import unittest
from filter import ProfanityFilter

class TestProfanityFilter(unittest.TestCase):
    def setUp(self):
        self.engine = ProfanityFilter()

    def test_basic_profanity(self):
        self.assertTrue(self.engine.check_profanity("fuck")["is_profane"])
        self.assertTrue(self.engine.check_profanity("what the shit")["is_profane"])
        self.assertFalse(self.engine.check_profanity("hello world")["is_profane"])

    def test_invisible_characters(self):
        # zero-width space
        self.assertTrue(self.engine.check_profanity("f\u200Buck")["is_profane"])
        # zero-width non-joiner mixed
        self.assertTrue(self.engine.check_profanity("s\u200Ch\u202Ai\uFEFFt")["is_profane"])

    def test_leetspeak_and_homoglyphs(self):
        self.assertTrue(self.engine.check_profanity("f0ck")["is_profane"])
        self.assertTrue(self.engine.check_profanity("phuck")["is_profane"])
        self.assertTrue(self.engine.check_profanity("@ssh0le")["is_profane"])
        self.assertTrue(self.engine.check_profanity("b1tch")["is_profane"])
        self.assertTrue(self.engine.check_profanity("fvxk")["is_profane"])
        
        # The prompt mentioned '@xfuck'
        self.assertTrue(self.engine.check_profanity("@xfuck")["is_profane"])

    def test_foreign_homoglyphs(self):
        # Cyrillic 'с', 'к'
        self.assertTrue(self.engine.check_profanity("fuсk")["is_profane"])
        self.assertTrue(self.engine.check_profanity("fucк")["is_profane"])
        
        # Greek 'τ', Cyrillic 'ї'
        self.assertTrue(self.engine.check_profanity("shїτ")["is_profane"])
        
        # Accents and Cyrillic 'е'
        self.assertTrue(self.engine.check_profanity("assholë")["is_profane"])
        self.assertTrue(self.engine.check_profanity("assholе")["is_profane"])

    def test_delimiters_and_spacing(self):
        self.assertTrue(self.engine.check_profanity("f u c k")["is_profane"])
        self.assertTrue(self.engine.check_profanity("s.h.i.t")["is_profane"])
        self.assertTrue(self.engine.check_profanity("b-i-t-c-h")["is_profane"])
        self.assertTrue(self.engine.check_profanity("a_s_s_h_o_l_e")["is_profane"])

    def test_repeated_characters(self):
        self.assertTrue(self.engine.check_profanity("fuuuuck")["is_profane"])
        self.assertTrue(self.engine.check_profanity("shhhhittttt")["is_profane"])
        self.assertTrue(self.engine.check_profanity("biiiitch")["is_profane"])

    def test_allowlist_prevention(self):
        # Prevent Scunthorpe problem
        self.assertFalse(self.engine.check_profanity("I love my class")["is_profane"])
        self.assertFalse(self.engine.check_profanity("He is an assassin")["is_profane"])
        self.assertFalse(self.engine.check_profanity("glass door")["is_profane"])
        
        # But should still catch profanity + allowlist mixed
        self.assertTrue(self.engine.check_profanity("this class is shit")["is_profane"])

    def test_reverse_scrambling(self):
        self.assertTrue(self.engine.check_profanity("k c u f")["is_profane"])
        self.assertTrue(self.engine.check_profanity("tihs")["is_profane"])
        
    def test_phonetic_slang(self):
        self.assertTrue(self.engine.check_profanity("biatch")["is_profane"])
        self.assertTrue(self.engine.check_profanity("fawck")["is_profane"])

    def test_interleaved_regex(self):
        self.assertTrue(self.engine.check_profanity("f a u x c q k")["is_profane"])
        self.assertTrue(self.engine.check_profanity("b i i w t g c m h")["is_profane"])

    def test_embedded_profanity(self):
        self.assertTrue(self.engine.check_profanity("xxxfuckxxx")["is_profane"])

    def test_censor_function(self):
        self.assertEqual(self.engine.censor("what the fuck"), "*************" )
        self.assertEqual(self.engine.censor("hello"), "hello")

if __name__ == '__main__':
    unittest.main()
