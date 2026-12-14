"""Tests for EEE-specific bug fixes (issues #6, #7, #12 partial)."""
from unittest import TestCase

from modern_greek_inflexion_eee.verb import Verb as VerbEEE
from modern_greek_inflexion_eee.verb.recognize import recognize_active_non_past_conjugation
from modern_greek_inflexion_eee.resources.variables import ACTIVE, PASSIVE, CONJUGATION_IND, CON2A_ACT, \
    CON2A_ACT_MODAL, CON2C_ACT, PRESENT, PARATATIKOS, IMPERF, IND, SG, PL
from modern_greek_inflexion_eee.verb.create.forms.all.persons.create_all_past_personal_forms import \
    create_all_past_personal_forms
from modern_greek_inflexion_eee.verb.create.forms.all.persons.create_all_present_personal_forms import \
    create_all_present_personal_forms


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


class EmptyImperativeCell(TestCase):
    def test_no_empty_string_in_passive_imperative_2sg(self):
        cell = VerbEEE('συμβουλεύομαι').all()['conjunctive']['passive']['imp']['sg']['sec']
        self.assertEqual(cell, {'συμβουλέψου'})

    def test_lone_empty_string_becomes_empty_set(self):
        cell = VerbEEE('αίρομαι').all()['conjunctive']['passive']['imp']['sg']['sec']
        self.assertEqual(cell, set())


class ImperfectDoesNotDependOnSetOrder(TestCase):
    """The imperfect must not depend on the order of a set, which changes with the hash seed."""

    PASSIVE_VERBS = ['αναθυμώ', 'καταλυπώ', 'λυπώ', 'μισώ', 'τριτεγγυώ', 'αλληλεξαρτώμαι',
                     'αναρριχώμαι', 'αποκοιμιέμαι', 'αποκοιμώμαι', 'απορροφώμαι', 'μισιέμαι', 'υπερπηδώμαι']

    def test_present_alternatives_in_any_order_give_one_conjugation(self):
        # αναθέτω: neither of its two codes is in the fixed order, so only the sorted loop keeps it stable
        for word in [*self.PASSIVE_VERBS, 'αναθέτω']:
            alternatives = sorted(VerbEEE(word).basic_forms[PRESENT][PASSIVE])
            self.assertEqual(create_all_present_personal_forms(alternatives, PASSIVE)[1],
                             create_all_present_personal_forms(alternatives[::-1], PASSIVE)[1], word)

    def test_past_forms_in_any_order_give_one_paradigm(self):
        past = sorted(VerbEEE('γδάρω').basic_forms[PARATATIKOS][ACTIVE])
        first = create_all_past_personal_forms(past, 'γδάρω', IMPERF, ACTIVE)
        self.assertEqual(first, create_all_past_personal_forms(past[::-1], 'γδάρω', IMPERF, ACTIVE))
        self.assertTrue(all(form.startswith('γδ') for form in first[IND][PL]['pri']), first[IND][PL]['pri'])

    def test_passive_imperfect_has_the_basic_imperfect_forms(self):
        for word in self.PASSIVE_VERBS:
            verb = VerbEEE(word)
            basic = set(verb.basic_forms[PARATATIKOS][PASSIVE])
            got = set(verb.all()[PARATATIKOS][PASSIVE][IND][SG]['pri'])
            self.assertLessEqual(basic, got, word)


class PassiveImperfectForms(TestCase):
    """λυπώ follows its en.wiktionary table of 2026-12-25, less λυπόντανε (no earlier version gave it)."""

    def cells(self, word):
        ind = VerbEEE(word).all()[PARATATIKOS][PASSIVE][IND]
        return [set(ind[number][person]) for number in (SG, PL) for person in ('pri', 'sec', 'ter')]

    def test_lypo_has_the_lypamai_type_imperfect(self):
        self.assertEqual(self.cells('λυπώ'), [
            {'λυπόμουν', 'λυπόμουνα'}, {'λυπόσουν', 'λυπόσουνα'}, {'λυπόταν', 'λυπότανε'},
            {'λυπόμασταν', 'λυπόμαστε', 'λυπούμασταν'}, {'λυπόσασταν', 'λυπόσαστε'},
            {'λυπούνταν', 'λυπόνταν', 'λυπόντουσαν'}])
        for word in ('καταλυπώ', 'αναθυμώ'):
            self.assertEqual(self.cells(word)[0], {word[:-1] + 'όμουν', word[:-1] + 'όμουνα'}, word)

    def test_omai_verbs_keep_the_stress_on_the_ending(self):
        self.assertEqual(self.cells('αναρριχώμαι'), [
            {'αναρριχόμουν', 'αναρριχόμουνα'}, {'αναρριχόσουν', 'αναρριχόσουνα'},
            {'αναρριχόταν', 'αναρριχότανε', 'αναρριχάτο'},
            {'αναρριχόμασταν', 'αναρριχόμαστε'}, {'αναρριχόσασταν', 'αναρριχόσαστε'},
            {'αναρριχόνταν', 'αναρριχόντουσαν', 'αναρριχώντο'}])
        *_, third_plural = self.cells('τριτεγγυώ')
        self.assertIn('τριτεγγυόνταν', third_plural)
        self.assertNotIn('τριτεγγύονταν', third_plural)

    def test_forms_of_the_earlier_hash_seeds_stay(self):
        """An outside source supports each of these forms."""
        for word in ('αλληλεξαρτώμαι', 'αναρριχώμαι', 'αποκοιμώμαι', 'απορροφώμαι', 'τριτεγγυώ', 'υπερπηδώμαι'):
            stem = word.removesuffix('ώμαι').removesuffix('ώ')
            cells = self.cells(word)
            for cell, ending in ((0, 'όμουνα'), (1, 'όσουνα'), (2, 'ότανε'), (5, 'όντουσαν')):
                self.assertIn(stem + ending, cells[cell], word)
        for word in ('μισώ', 'μισιέμαι'):
            self.assertIn('μισούντο', self.cells(word)[5], word)
        for word in ('λυπώ', 'καταλυπώ', 'αναθυμώ'):
            self.assertIn(word[:-1] + 'ούμασταν', self.cells(word)[3], word)

    def test_no_artifact_forms(self):
        self.assertEqual(self.cells('αποκοιμιέμαι')[0], {'αποκοιμόμουν', 'αποκοιμόμουνα'})
        for word in ImperfectDoesNotDependOnSetOrder.PASSIVE_VERBS:
            for cell in self.cells(word):
                self.assertFalse([f for f in cell if 'οό' in f or f.endswith(('έμην', 'ονταν'))], (word, cell))
