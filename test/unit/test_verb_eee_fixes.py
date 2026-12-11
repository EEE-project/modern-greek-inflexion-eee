"""Tests for EEE-specific bug fixes (issues #6, #7, #12 partial)."""
from unittest import TestCase

from modern_greek_inflexion_eee.verb import Verb as VerbEEE
from modern_greek_inflexion_eee.verb.recognize import recognize_active_non_past_conjugation
from modern_greek_inflexion_eee.resources.variables import ACTIVE, PASSIVE, CONJUGATION_IND, CON2A_ACT, \
    CON2A_ACT_MODAL, CON2C_ACT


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


class ModalContractedVerbs(TestCase):
    """Contracted -άω verbs (φυσάω-class) cited modally by their 3rd-singular
    surface form (φυσάει) previously produced no conjunctive/aorist forms at
    all -- the modal-citation stem derivation only ever handled the simple,
    non-contracted -ω class (e.g. βρέχω/βρέχει). See test_verb.py's
    test_verb_modal_fisaei_contracted_verb_cited_impersonally for the full
    expected shape; these are additional -άω-class verbs confirming the fix
    isn't overfit to φυσάει specifically."""

    def test_ponaei_conjunctive(self):
        self.assertIn('πονέσει', conj_active('πονάει'))

    def test_ponaei_aorist(self):
        self.assertIn('πόνεσε', aorist_active('πονάει'))

    def test_ksexnaei_conjunctive(self):
        self.assertIn('ξεχάσει', conj_active('ξεχνάει'))

    def test_ksexnaei_aorist(self):
        self.assertIn('ξέχασε', aorist_active('ξεχνάει'))

    def test_ponaei_paratatikos_restricted_to_3sg(self):
        """Separate, pre-existing bug found alongside the above: παρατατικός
        for a modal verb with 2+ competing basic forms (πονούσε/πόναγε here)
        depended on Python's set iteration order -- see test_verb.py's
        test_verb_modal_fisaei_contracted_verb_cited_impersonally for the
        root cause and fix. Both real forms must appear, restricted to 3sg."""
        result = VerbEEE('πονάει').all()['paratatikos']
        self.assertEqual(result, {'active': {'ind': {'sg': {'ter': {'πονούσε', 'πόναγε'}}}}})

    def test_ksexnaei_paratatikos_restricted_to_3sg(self):
        result = VerbEEE('ξεχνάει').all()['paratatikos']
        self.assertEqual(result, {'active': {'ind': {'sg': {'ter': {'ξεχνούσε', 'ξέχναγε'}}}}})

    def test_modal_citation_is_con2a_act_modal(self):
        self.assertEqual(recognize_active_non_past_conjugation('φυσάει')[CONJUGATION_IND], CON2A_ACT_MODAL)

    def test_regular_citation_stays_con2a_act(self):
        self.assertEqual(recognize_active_non_past_conjugation('φυσάω')[CONJUGATION_IND], CON2A_ACT)

    def test_two_syllable_modal_citation_stays_con2c_act(self):
        self.assertEqual(recognize_active_non_past_conjugation('πάει')[CONJUGATION_IND], CON2C_ACT)

    def test_filoxenoumai_aorist(self):
        self.assertIn('φιλοξενήθηκα', aorist_passive('φιλοξενούμαι'))

    def test_aisthanomai_conjunctive(self):
        self.assertIn('αισθανθώ', conj_passive('αισθάνομαι'))

    def test_aisthanomai_aorist(self):
        self.assertIn('αισθάνθηκα', aorist_passive('αισθάνομαι'))


class IrregularTablesWithNoneEntries(TestCase):
    """Verbs whose irregular-root tables held None returned no aorist: the lookup returned before the rules ran."""

    def test_axizo_aorist(self):
        self.assertIn('άξισα', aorist_active('αξίζω'))

    def test_chrostao_aorist(self):
        self.assertIn('χρώστησα', aorist_active('χρωστάω'))

    def test_efthynomai_aorist(self):
        self.assertIn('ευθύνθηκα', aorist_passive('ευθύνομαι'))
