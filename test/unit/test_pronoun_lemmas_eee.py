"""Tests for the pronoun lemma classification data (EEE addition, for
modern-greek-backend-eee's pronoun/article dispatch)."""
from unittest import TestCase

from modern_greek_inflexion_eee import (
    Pronoun,
    PRONOUN_LEMMAS,
    PRONOUN_LEMMAS_GENDERED,
    PRONOUN_LEMMAS_PERSONAL,
    PRONOUN_LEMMAS_INDECLINABLE,
)


class PronounLemmaClassification(TestCase):

    def test_no_overlap_between_categories(self):
        self.assertEqual(set(), PRONOUN_LEMMAS_GENDERED & PRONOUN_LEMMAS_PERSONAL)
        self.assertEqual(set(), PRONOUN_LEMMAS_GENDERED & PRONOUN_LEMMAS_INDECLINABLE)
        self.assertEqual(set(), PRONOUN_LEMMAS_PERSONAL & PRONOUN_LEMMAS_INDECLINABLE)

    def test_pronoun_lemmas_is_the_union(self):
        self.assertEqual(
            PRONOUN_LEMMAS,
            PRONOUN_LEMMAS_GENDERED | PRONOUN_LEMMAS_PERSONAL | PRONOUN_LEMMAS_INDECLINABLE,
        )

    def test_every_lemma_actually_works(self):
        """Regression guard: every classified lemma must not raise."""
        for lemma in PRONOUN_LEMMAS:
            Pronoun(lemma).all()

    def test_gendered_lemmas_have_real_gender_keys(self):
        for lemma in PRONOUN_LEMMAS_GENDERED:
            forms = Pronoun(lemma).all()
            genders = {g for num in forms for g in forms[num]}
            self.assertNotEqual({"nd"}, genders, f"{lemma} is nd-only, not gendered")

    def test_personal_lemmas_have_only_nd_gender(self):
        for lemma in PRONOUN_LEMMAS_PERSONAL:
            forms = Pronoun(lemma).all()
            genders = {g for num in forms for g in forms[num]}
            self.assertEqual({"nd"}, genders)
            numbers = set(forms.keys())
            self.assertNotEqual({"nd"}, numbers, f"{lemma} has no real Number axis")

    def test_indeclinable_lemmas_are_fully_flat(self):
        for lemma in PRONOUN_LEMMAS_INDECLINABLE:
            forms = Pronoun(lemma).all()
            self.assertEqual({"nd"}, set(forms.keys()))
            self.assertEqual({"nd"}, set(forms["nd"].keys()))
