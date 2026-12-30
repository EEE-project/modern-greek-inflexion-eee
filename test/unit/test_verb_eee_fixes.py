"""Tests for EEE-specific bug fixes (issues #6, #7, #12 partial)."""
from unittest import TestCase

from modern_greek_accentuation_eee.accentuation import put_accent_on_the_antepenultimate, remove_all_diacritics

from modern_greek_inflexion_eee.verb import Verb as VerbEEE
from modern_greek_inflexion_eee.verb.recognize import recognize_active_non_past_conjugation
from modern_greek_inflexion_eee.resources.variables import ACTIVE, PASSIVE, CONJUGATION_IND, CON2A_ACT, \
    CON2A_ACT_MODAL, CON2C_ACT, PRESENT, PARATATIKOS, CONJUNCTIVE, AORIST, IMPERF, IND, SG, PL, PASSIVE_PERFECT_PARTICIPLE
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
        self.assertEqual(cell, {'συμβουλέψου', 'συμβουλεύσου'})

    def test_forms_that_the_corpus_holds(self):
        """One verb for each stem ending: -ευτ- with -εύσου, -σθ- and -αυτ-."""
        for word, *forms in (('αποδεσμεύομαι', 'αποδεσμεύσου'),
                             ('συγκλείομαι', 'συγκλείσου'),
                             ('παύομαι', 'πάψου', 'παύσου')):
            self.assertEqual(VerbEEE(word).all()['conjunctive']['passive']['imp']['sg']['sec'], set(forms), word)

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


class PassivePerfectiveStem(TestCase):
    """ΛΚΝ: στήνω, στήθηκα; στέκομαι, στάθηκα; ξυπολιέμαι, ξυπολύθηκα, ξυπολυθεί."""

    def test_stem_of_the_dictionary(self):
        for word, stem in (('στήνω', 'στηθ'), ('στήνομαι', 'στηθ'), ('ξαναστήνομαι', 'ξαναστηθ'), ('στέκομαι', 'σταθ'),
                           ('ξυπολιέμαι', 'ξυπολυθ')):
            basic = VerbEEE(word).basic_forms
            self.assertEqual(basic[CONJUNCTIVE][PASSIVE], {stem + 'ώ'}, word)
            self.assertEqual(basic[AORIST][PASSIVE], {put_accent_on_the_antepenultimate(stem + 'ηκα')}, word)

    def test_participle_outside_the_corpus(self):
        """ΛΚΝ: μππ. ξυπολυμένος."""
        self.assertEqual(VerbEEE('ξυπολιέμαι').basic_forms.get(PASSIVE_PERFECT_PARTICIPLE),
                         {'ξυπολυμένος/ξυπολυμένη/ξυπολυμένο'})


class PassiveImperfectForms(TestCase):
    """The forms of the tables in en.wiktionary and in the ΛΚΝ (read on 2026-12-25), where a verb has one."""

    AMAI = [{'όμουν', 'όμουνα'}, {'όσουν', 'όσουνα'}, {'όταν', 'ότανε'},
            {'όμασταν', 'όμαστε', 'ούμασταν'}, {'όσασταν', 'όσαστε'}, {'όνταν', 'όντανε', 'όντουσαν', 'ούνταν', 'ούντανε'}]
    OMAI = [{'όμουν'}, {'όσουν'}, {'όταν', 'άτο'},
            {'όμασταν', 'όμαστε'}, {'όσασταν', 'όσαστε'}, {'όνταν', 'ώντο'}]
    SPOKEN = [{'όμουνα'}, {'όσουνα'}, {'ότανε'}, set(), set(), {'όντουσαν'}]

    def cells(self, word):
        ind = VerbEEE(word).all()[PARATATIKOS][PASSIVE][IND]
        return [set(ind[number][person]) for number in (SG, PL) for person in ('pri', 'sec', 'ter')]

    def presents(self, word):
        return set(VerbEEE(word).all()[PRESENT][PASSIVE][IND][SG]['pri'])

    def test_only_the_types_of_the_dictionary(self):
        """Only -ούμαι: ΛΚΝ Ρ10.9 or the Academy of Athens. Only -ώμαι: ΛΚΝ Ρ11. θυροκολλώ: ΛΚΝ -ώμαι and -ούμαι."""
        oumai, omai = (('ούμαι', 'ούμουν'),), (('ώμαι', 'όμουν'),)
        for types, words in (
                (oumai, 'αιτιοκρατούμαι αιτιολογώ αιτιολογούμαι ανακινώ ανακινούμαι τοποθετώ τοποθετούμαι ανατοποθετώ '
                        'ανατοποθετούμαι επανατοποθετώ επανατοποθετούμαι ξανατοποθετούμαι αυτοσυγκρατούμαι δολοφονώ '
                        'δολοφονούμαι καταχειροκροτώ καταχειροκροτάω καταχειροκροτούμαι κληρονομώ κληρονομάω '
                        'κληρονομούμαι μαγνητοφωνώ μαγνητοφωνούμαι ομιλώ ομιλούμαι πρωτοκολλώ πρωτοκολλούμαι ταλαιπωρώ '
                        'ταλαιπωρούμαι τρομοκρατώ τρομοκρατούμαι αναψηλαφώ αυτονομώ αυτονομούμαι ξαναζητούμαι '
                        'αγγλοκρατούμαι αραβοκρατούμαι παπαδοκρατούμαι υποεκτιμούμαι θυροκολλούμαι'),
                (omai, 'προσαρτώ προσαρτώμαι αναπροσαρτώ αποπροσαρτώ επικολλώ επικολλάω επικολλώμαι υπερεκτιμώ '
                       'υπερεκτιμάω υπερεκτιμώμαι υποεκτιμώ υποεκτιμώμαι υπερτιμώ υπερτιμάω υπερτιμώμαι θυροκολλώμαι'),
                (oumai + omai, 'θυροκολλώ')):
            for word in words.split():
                stem = next(word.removesuffix(e) for e in ('ούμαι', 'ώμαι', 'άω', 'ώ') if word.endswith(e))
                self.assertEqual(self.presents(word), {stem + present for present, _ in types}, word)
                cells = self.cells(word)
                self.assertEqual(cells[0], {stem + imperfect for _, imperfect in types}, word)
                self.assertFalse([f for cell in cells for f in cell if 'ιό' in f or 'ιού' in f], word)

    def test_lemma_in_iemai_keeps_its_own_type(self):
        for word in ('τοποθετιέμαι', 'ομιλιέμαι', 'υποεκτιμιέμαι', 'προσαρτιέμαι', 'επικολλιέμαι'):
            self.assertIn(word, self.presents(word))
            self.assertIn(word.removesuffix('έμαι') + 'όμουν', self.cells(word)[0], word)

    def test_type_in_use_stays(self):
        """The corpus has these forms."""
        for form, word in (('κυβερνιόταν', 'κυβερνώ'), ('κινιόταν', 'κινώ'), ('ασχολιόταν', 'ασχολούμαι'),
                           ('απορροφούνταν', 'απορροφώ')):
            self.assertIn(form, self.cells(word)[2], word)

    def test_no_series_of_another_word(self):
        """πετόμουν belongs to πέτομαι, συνίστατο to συνίσταμαι; κατάρατο is the neuter of the adjective κατάρατος."""
        for word in ('πετώ', 'πετάω', 'αναπετάω', 'ξαναπετώ', 'ξεπετάω', 'πετιέμαι', 'αναπετιέμαι', 'ξαναπετιέμαι',
                     'ξεπετιέμαι', 'κρεμιέμαι', 'ξεκρεμιέμαι', 'βουλιέμαι', 'αλληλεξαρτιέμαι'):
            stem = next(word.removesuffix(e) for e in ('ιέμαι', 'άω', 'ώ') if word.endswith(e))
            self.assertEqual(self.cells(word)[0], {stem + 'ιόμουν', stem + 'ιόμουνα'}, word)
        self.assertEqual(self.cells('συνιστώμαι'), [{'συνιστ' + e for e in cell} for cell in self.OMAI])
        for word in ('καταριέμαι', 'καταρώμαι'):
            cells = self.cells(word)
            self.assertEqual((cells[0], cells[2]), ({'καταριόμουν', 'καταριόμουνα'}, {'καταριόταν', 'καταριότανε'}), word)
        # here the present has the type of the series: κρέμαμαι, παρίσταμαι
        self.assertIn('κρεμόμουν', self.cells('κρεμώ')[0])
        self.assertIn('παριστάμην', self.cells('παριστώ')[0])

    def test_poio_has_no_spoken_long_third_plural(self):
        for word in ('χρησιμοποιώ', 'ειδοποιώ', 'χρησιμοποιούμαι'):
            third_plural = self.cells(word)[5]
            self.assertFalse([f for f in third_plural if f.endswith('ποιόντανε')], word)
            self.assertIn(word.removesuffix('ώ').removesuffix('ούμαι') + 'ούνταν', third_plural, word)
        self.assertIn('χρησιμοποιόνταν', self.cells('χρησιμοποιώ')[5])

    def test_lypo_has_the_lypamai_type_imperfect(self):
        self.assertEqual(self.cells('λυπώ'), [
            {'λυπόμουν', 'λυπόμουνα'}, {'λυπόσουν', 'λυπόσουνα'}, {'λυπόταν', 'λυπότανε'},
            {'λυπόμασταν', 'λυπόμαστε', 'λυπούμασταν'}, {'λυπόσασταν', 'λυπόσαστε'},
            {'λυπούνταν', 'λυπούντανε', 'λυπόνταν', 'λυπόντανε', 'λυπόντουσαν'}])
        for word in ('καταλυπώ', 'αναθυμώ'):
            self.assertEqual(self.cells(word)[0], {word[:-1] + 'όμουν', word[:-1] + 'όμουνα'}, word)

    def test_amai_verbs_have_every_form_of_the_table(self):
        for word in ('θυμάμαι', 'κοιμάμαι', 'παρακοιμάμαι', 'φοβάμαι'):
            self.assertEqual(self.cells(word), [{word[:-4] + e for e in cell} for cell in self.AMAI], word)

    def test_iemai_verbs_have_the_long_third_plural(self):
        self.assertEqual(self.cells('αγαπώ')[5], {'αγαπιόνταν', 'αγαπιόντανε', 'αγαπιόντουσαν', 'αγαπιούνταν',
                                                  'αγαπιούντανε'})

    def test_oumai_verbs_have_the_long_third_person(self):
        """School grammar (Chatzisavvidis, Chatzisavvidou), θεωρούμαι: -ούντανε in the singular and in the plural."""
        for word in ('θεωρώ', 'στερώ', 'χρησιμοποιώ'):
            cells, stem = self.cells(word), word.removesuffix('ώ')
            for cell in (cells[2], cells[5]):
                self.assertLessEqual({stem + 'ούνταν', stem + 'ούντανε'}, cell, word)

    def test_spoken_omai_verbs_have_every_form_of_the_table(self):
        for word in ('εγγυώμαι', 'ηττώμαι'):
            self.assertEqual(self.cells(word),
                             [{word[:-4] + e for e in cell | spoken} for cell, spoken in zip(self.OMAI, self.SPOKEN)],
                             word)

    def test_omai_verbs_have_the_series_of_their_class(self):
        """ΛΚΝ: ανακλώ is the model of class 10.8, the -ώμαι form of the others or of their simple verb is in class 11."""
        for word in ('ανακλώ', 'ανακτώ', 'διασπάω', 'διασπώ', 'ερευνώ', 'αναρτώ', 'εκτιμώ', 'εκτιμώμαι',
                     'εξαρτώ', 'εξαρτώμαι', 'αλληλοεξαρτώμαι', 'βιοδιασπώ', 'ερωτώ', 'συνιστώ', 'υποτιμώ',
                     'υπερτιμώ', 'υπερνικώ', 'απορροφώ', 'κυβερνώ', 'περιπλανώμαι',
                     'προσμετρώ', 'υποεκτιμώ', 'υποεκτιμώμαι'):
            stem = word.removesuffix('ώμαι').removesuffix('άω').removesuffix('ώ')
            for cell, endings in zip(self.cells(word), self.OMAI):
                self.assertLessEqual({stem + e for e in endings - {'άτο', 'ώντο'}}, cell, word)

    def test_active_lemma_has_the_series_of_its_passive_lemma(self):
        for active in ('υπερπηδώ', 'υποτιμώ', 'απορροφώ', 'ερευνώ'):
            for cell, passive_cell, endings in zip(self.cells(active), self.cells(active[:-1] + 'ώμαι'), self.OMAI):
                self.assertLessEqual({active[:-1] + e for e in endings}, cell & passive_cell, active)

    def test_apato_has_both_series(self):
        """en.wiktionary: απατώμαι and the colloquial απατιέμαι."""
        for word in ('απατώ', 'απατώμαι', 'εξαπατώ', 'εξαπατώμαι'):
            stem = word.removesuffix('ώμαι').removesuffix('ώ')
            self.assertLessEqual({stem + 'όμουν', stem + 'ιόμουν'}, self.cells(word)[0], word)

    def test_iemai_series_needs_the_corpus_or_a_present_in_iemai(self):
        for word in ('ανακλώ', 'ανακτώ', 'διασπώ', 'ερευνώ'):
            self.assertFalse([f for cell in self.cells(word) for f in cell if 'ιό' in f or 'ιού' in f], word)
        for word in ('αγαπώ', 'αγαπάω', 'μετρώ', 'τραβώ'):
            stem = word.removesuffix('άω').removesuffix('ώ')
            self.assertIn(stem + 'ιόμουν', self.cells(word)[0], word)
            self.assertNotIn(stem + 'όμουν', self.cells(word)[0], word)

    def test_oumai_series_needs_the_corpus_or_a_present_in_oumai(self):
        for word in ('βιοδιασπώ', 'ερωτώ', 'απεξαρτώ', 'διαιτώ'):
            self.assertFalse([f for cell in self.cells(word) for f in cell if 'ούμ' in f or 'ούν' in f], word)
        for word in ('θεωρώ', 'στερώ', 'ωφελώ'):
            self.assertIn(word.removesuffix('ώ') + 'ούμουν', self.cells(word)[0], word)

    def test_iota_of_the_stem_is_not_part_of_the_ending(self):
        for word in ('αιτιώμαι', 'αγαλλιώμαι', 'αγαλλιώ', 'εποφθαλμιώμαι', 'εποφθαλμιώ'):
            stem = word.removesuffix('ώμαι').removesuffix('ώ')
            self.assertEqual(self.cells(word), [{stem + e for e in cell} for cell in self.OMAI], word)
        for word, third_plural in (('κλείομαι', 'κλείονταν'), ('κλείω', 'κλείονταν'), ('καίομαι', 'καίονταν'),
                                   ('σείομαι', 'σείονταν'), ('κυλίομαι', 'κυλίονταν'), ('χρίομαι', 'χρίονταν')):
            stem = remove_all_diacritics(third_plural.removesuffix('ονταν'))
            self.assertEqual(self.cells(word), [
                {stem + 'όμουν', stem + 'όμουνα'}, {stem + 'όσουν', stem + 'όσουνα'}, {stem + 'όταν', stem + 'ότανε'},
                {stem + 'όμασταν', stem + 'όμαστε'}, {stem + 'όσασταν', stem + 'όσαστε'},
                {third_plural, stem + 'όντουσαν'}], word)

    def test_omai_verbs_keep_the_stress_on_the_ending(self):
        self.assertEqual(self.cells('αναρριχώμαι'), [
            {'αναρριχόμουν', 'αναρριχόμουνα'}, {'αναρριχόσουν', 'αναρριχόσουνα'},
            {'αναρριχόταν', 'αναρριχότανε', 'αναρριχάτο'},
            {'αναρριχόμασταν', 'αναρριχόμαστε'}, {'αναρριχόσασταν', 'αναρριχόσαστε'},
            {'αναρριχόνταν', 'αναρριχόντουσαν', 'αναρριχώντο'}])
        # the ΛΚΝ has only τριτεγγυώμαι Ρ11: no τριτεγγυούμαι, no τριτεγγυούνταν
        self.assertEqual(self.presents('τριτεγγυώ'), {'τριτεγγυώμαι'})
        _, _, third_singular, _, _, third_plural = self.cells('τριτεγγυώ')
        self.assertEqual(third_singular, {'τριτεγγυάτο', 'τριτεγγυόταν', 'τριτεγγυότανε'})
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
            self.assertIn('μισείτο', self.cells(word)[2], word)
            self.assertIn('μισούντο', self.cells(word)[5], word)
        for word in ('λυπώ', 'καταλυπώ', 'αναθυμώ'):
            self.assertIn(word[:-1] + 'ούμασταν', self.cells(word)[3], word)

    def test_no_artifact_forms(self):
        self.assertEqual(self.cells('αποκοιμιέμαι')[0], {'αποκοιμόμουν', 'αποκοιμόμουνα'})
        for word in ImperfectDoesNotDependOnSetOrder.PASSIVE_VERBS:
            for cell in self.cells(word):
                self.assertFalse([f for f in cell if 'οό' in f or f.endswith(('έμην', 'ονταν'))], (word, cell))


class ImpersonalDeponentsGetNoMadeUpSubjunctive(TestCase):
    """The first rule for a lemma in -εται would give the impersonals of these deponents a form with two accents."""

    def test_no_passive_subjunctive(self):
        for word in ('γίνεται', 'έρχεται', 'διέρχεται', 'κάθεται'):
            with self.subTest(word=word):
                self.assertEqual(conj_passive(word), set())
