"""Tests for EEE-specific bug fixes (issues #6, #7, #12 partial)."""
from unittest import TestCase

from modern_greek_inflexion_eee.verb import Verb as VerbEEE
from modern_greek_inflexion_eee.resources.variables import ACTIVE, PASSIVE


def conj_active(verb):
    return VerbEEE(verb).basic_forms.get('conjunctive', {}).get(ACTIVE, set())


def conj_passive(verb):
    return VerbEEE(verb).basic_forms.get('conjunctive', {}).get(PASSIVE, set())


def aorist_active(verb):
    return VerbEEE(verb).basic_forms.get('aorist', {}).get(ACTIVE, set())


def aorist_passive(verb):
    return VerbEEE(verb).basic_forms.get('aorist', {}).get(PASSIVE, set())


class Issue12IrregularVerbs(TestCase):
    """Issue #12: απέχω, φταίω conjunctive/aorist fixes."""

    def test_apexo_conjunctive_has_perfective(self):
        self.assertIn('απόσχω', conj_active('απέχω'))

    def test_ftaio_conjunctive(self):
        self.assertIn('φταίξω', conj_active('φταίω'))

    def test_ftaio_aorist(self):
        self.assertIn('έφταιξα', aorist_active('φταίω'))


class Issue6XeExCompounds(TestCase):
    """Issue #6: ξε-/εξ- compound verbs generate correct perfective forms."""

    def test_xefevgo_conjunctive(self):
        self.assertIn('ξεφύγω', conj_active('ξεφεύγω'))

    def test_xefevgo_aorist(self):
        self.assertIn('ξέφυγα', aorist_active('ξεφεύγω'))

    def test_exetazo_conjunctive(self):
        self.assertIn('εξετάσω', conj_active('εξετάζω'))

    def test_exetazo_aorist(self):
        self.assertIn('εξέτασα', aorist_active('εξετάζω'))

    def test_xepleno_conjunctive(self):
        self.assertIn('ξεπλύνω', conj_active('ξεπλένω'))

    def test_xepleno_aorist(self):
        self.assertIn('ξέπλυνα', aorist_active('ξεπλένω'))


class Issue7DeponentVerbs(TestCase):
    """Issue #7: passive-only (deponent) verbs generate aorist/conjunctive."""

    def test_filoxenoumai_conjunctive(self):
        self.assertIn('φιλοξενηθώ', conj_passive('φιλοξενούμαι'))

    def test_filoxenoumai_aorist(self):
        self.assertIn('φιλοξενήθηκα', aorist_passive('φιλοξενούμαι'))

    def test_aisthanomai_conjunctive(self):
        self.assertIn('αισθανθώ', conj_passive('αισθάνομαι'))

    def test_aisthanomai_aorist(self):
        self.assertIn('αισθάνθηκα', aorist_passive('αισθάνομαι'))
