from unittest import TestCase

from modern_greek_inflexion_eee import Verb
from modern_greek_inflexion_eee.resources.variables import ACTIVE, AORIST, PASSIVE


def past(lemma, person='pri'):
    return Verb(lemma).all()[AORIST][PASSIVE]['ind']['sg'][person]


def subjunctive(lemma, person='pri'):
    return Verb(lemma).create_conjunctive()[PASSIVE]['ind']['sg'][person]


class VerbTestPassivePast(TestCase):

    def test_a_verb_cited_in_the_3rd_singular_has_no_other_persons(self):
        # φάει, unlike φάγει, is also the 3rd singular of the whole verb φάω
        for lemma, ter in (('τρώει', {'φάγει', 'φάει'}), ('καλοτρώγει', {'καλοφάγει', 'καλοφάει'}), ('πηγαίνει', {'πάει'})):
            with self.subTest(lemma):
                self.assertDictEqual(Verb(lemma).create_conjunctive()[ACTIVE], {'ind': {'sg': {'ter': ter}}})

    def test_only_the_compounds_of_vlepo_have_the_past_in_eid(self):
        self.assertEqual(past('κλειδώνω'), {'κλειδώθηκα'})
        self.assertIn('ειδώθηκα', past('βλέπω'))

    def test_a_compound_takes_a_listed_past_only_when_the_word_list_has_it(self):
        for lemma, wrong, right in (('καθίσταμαι', 'καθστάθηκα', 'κατέστην'), ('χαίρομαι', 'χάρθηκα', 'χάρηκα')):
            with self.subTest(lemma):
                self.assertNotIn(wrong, past(lemma))
                self.assertIn(right, past(lemma))

    def test_a_demotic_stem_in_t_has_no_learned_past(self):
        # συντάχτην passed the word list only as the noun συντάχτη
        self.assertNotIn('συντάχτην', past('συντάσσομαι'))
        self.assertNotIn('συντάχτη', past('συντάσσεται', 'ter'))
        self.assertIn('κατέστην', past('καθίσταμαι'))

    def test_vrexomai_has_the_second_past_beside_the_regular_one(self):
        # the ΛΚΝ: βρέχτηκα, and also βράχηκα
        self.assertLessEqual({'βράχηκα', 'βρέχτηκα', 'βρέχθηκα'}, past('βρέχομαι'))
        self.assertLessEqual({'βραχώ', 'βρεχτώ', 'βρεχθώ'}, subjunctive('βρέχομαι'))
        self.assertLessEqual({'βράχηκε', 'βρέχτηκε'}, past('βρέχεται', 'ter'))
        self.assertLessEqual({'βραχεί', 'βρεχτεί'}, subjunctive('βρέχεται', 'ter'))

    def test_epairetai_gets_no_past_from_the_verb_without_the_prefix(self):
        # the ΛΚΝ: επαίρομαι is used mostly in the present stem
        self.assertNotIn(PASSIVE, Verb('επαίρεται').create_conjunctive())

    def test_stenaxorieme_has_the_subjunctive_in_eth_beside_the_one_in_ith(self):
        # the past of στεναχωριέμαι stays στεναχωρέθηκα only (test_verb_aorist)
        for lemma, stem in (('στεναχωριέμαι', 'στεναχωρ'), ('καταστεναχωριέμαι', 'καταστεναχωρ')):
            with self.subTest(lemma):
                self.assertEqual(subjunctive(lemma), {stem + 'εθώ', stem + 'ηθώ'})

    def test_a_compound_of_kathisto_has_the_passive_in_stath(self):
        # ΛΚΝ: εγκαθιστώ, παθ. αόρ. εγκαταστάθηκα, εγκατασταθεί (so also αποκαθιστώ, αντικαθιστώ, υποκαθιστώ)
        for lemma, right, subj, wrong in (
                ('εγκαθιστώ', 'εγκαταστάθηκα', 'εγκατασταθώ', 'εγκατάστηκα'),
                ('αποκαθίσταμαι', 'αποκαταστάθηκα', 'αποκατασταθώ', 'αποκατάστηκα'),
                ('υποκαθίσταμαι', 'υποκαταστάθηκα', 'υποκατασταθώ', 'υποκατάστηκα'),
                ('μετεγκαθιστώ', 'μετεγκαταστάθηκα', 'μετεγκατασταθώ', 'μετεγκατάστηκα')):
            with self.subTest(lemma):
                self.assertIn(right, past(lemma))
                self.assertNotIn(wrong, past(lemma))
                self.assertIn(subj, subjunctive(lemma))
        self.assertEqual(past('εγκαθίσταται', 'ter'), {'εγκαταστάθηκε'})
        self.assertEqual(subjunctive('εγκαθίσταται', 'ter'), {'εγκατασταθεί'})
        # the simple verb keeps only the learned forms
        self.assertEqual(past('καθίσταμαι'), {'κατέστην'})
        self.assertEqual(past('ξανακαθιστώ'), {'ξανακατέστην'})
        self.assertEqual(subjunctive('καθιστώ'), {'καταστώ'})

    def test_a_past_in_ika_on_a_bare_root_needs_the_word_list(self):
        for lemma, wrong, right in (('παρασταίνω', 'παράστηκα', 'παραστάθηκα'),
                                    ('αναπαρασταίνομαι', 'αναπαράστηκα', 'αναπαραστάθηκα'),
                                    ('συντάσσω', 'συντάγηκα', 'συντάχθηκα'),
                                    ('ανασυντάσσομαι', 'ανασυντάγηκα', 'ανασυντάχτηκα')):
            with self.subTest(lemma):
                self.assertNotIn(wrong, past(lemma))
                self.assertIn(right, past(lemma))
        self.assertIn('υποτάγηκα', past('υποτάσσω'))  # the word list has it

    def test_efistamai_takes_its_past_from_ep(self):
        self.assertEqual(past('εφίσταμαι'), {'επέστην'})
        self.assertEqual(subjunctive('εφίσταμαι'), {'επιστώ'})
        self.assertNotIn('imp', Verb('εφίσταμαι').create_conjunctive()[PASSIVE])

    def test_synado_has_no_passive_past(self):
        for lemma in ('συνάδω', 'συνάδομαι', 'συνάδεται'):
            with self.subTest(lemma):
                self.assertNotIn(PASSIVE, Verb(lemma).all().get(AORIST, {}))
                self.assertNotIn(PASSIVE, Verb(lemma).create_conjunctive())
                self.assertNotIn("passive_perfect_participle", Verb(lemma).all())
