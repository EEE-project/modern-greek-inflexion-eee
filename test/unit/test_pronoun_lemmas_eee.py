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
from modern_greek_inflexion_eee.exceptions import NotLegalAdjectiveException, NotLegalPronounException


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


class ShortStemDoesNotCrash(TestCase):
    """ὅς (the Ancient Greek relative pronoun) is not in any of this
    module's classified PRONOUN_LEMMAS sets -- it is not a lemma this
    library was ever designed to decline. But a caller that doesn't know
    that in advance (e.g. an Ancient-Greek pipeline trying every pronoun
    lemma against the Modern Greek backend, to see what sticks) used to
    hit an uncaught IndexError deep in the shared adjective-declension
    machinery Pronoun routes 2-letter-stem lemmas through
    (create_pron_basic.create_basic_forms -> adjective's
    create_all_basic_forms, see create_basic_adj.py's own fix and
    test_adj.py's test_short_os_shaped_stem_rejected_not_crashed).
    Confirms the real, originally-reported failing entry point -- not
    just the lower-level Adjective() one -- no longer crashes."""

    def test_pronoun_hos_raises_not_legal_adjective_not_indexerror(self):
        self.assertRaises(NotLegalAdjectiveException, Pronoun("ὅς").all)


class AncientOnlyPronounRaisesNotLegalPronoun(TestCase):
    """σύ, τίς, μιν, ὅδε (Ancient Greek personal/interrogative/relative
    pronouns, no Modern Greek reflex) used to hit create_pron_decl.py's
    create_all_pron_forms() catch-all `else: raise ValueError` -- a bare
    built-in with no message, indistinguishable from any other ValueError
    this call chain might raise for an unrelated reason. Confirms the
    dispatch's catch-all now raises the purpose-built exception instead,
    matching every other "not a legal word of this class" signal in this
    library (see create_basic_adj.py's NotLegalAdjectiveException)."""

    def test_ancient_only_pronouns_raise_not_legal_pronoun(self):
        for lemma in ["σύ", "τίς", "μιν", "ὅδε"]:
            self.assertRaises(NotLegalPronounException, Pronoun(lemma).all)
