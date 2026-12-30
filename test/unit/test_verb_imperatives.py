from unittest import TestCase

from modern_greek_inflexion_eee import Verb
from modern_greek_inflexion_eee.resources.variables import ACTIVE, IMP, PASSIVE, PRESENT


def imp_conj_act(v):
    return Verb(v).create_conjunctive()[ACTIVE][IMP]


def imp_conj_pass(v):
    return Verb(v).create_conjunctive()[PASSIVE][IMP]


def imp_cont_act(v):
    return Verb(v).create_imperfect_forms()[PRESENT][ACTIVE][IMP]


def imp_cont_pass(v):
    return Verb(v).create_imperfect_forms()[PRESENT][PASSIVE][IMP]


class VerbTestImperAct(TestCase):

    # IMPER_ACT_CONT_1
    def test_pinw(self):
        self.assertDictEqual(
            imp_cont_act('πίνω'),
            {'pl': {'sec': {'πίνετε'}}, 'sg': {'sec': {'πίνε'}}}

        )

    def test_verb_xairw_imper(self):
        self.assertDictEqual(
            imp_cont_act('χαίρω'),
            {'sg': {'sec': {'χαίρε'}}, 'pl': {'sec': {'χαίρετε'}}}

        )

    # IMPER_ACT_CONT_2A + IMPER_ACT_CONT_2B
    def test_milaw(self):
        self.assertDictEqual(
            imp_cont_act('μιλάω'),
            {'pl': {'sec': {'μιλάτε', 'μιλείτε'}},
             'sg': {'sec': {'μίλει', 'μίλαγε', 'μίλα'}}}

        )

    # IMER_ACT_CONT_2A
    def test_kathistw(self):
        self.assertDictEqual(
            imp_cont_act('καθιστώ'),
            {'pl': {'sec': {'καθιστάτε'}}, 'sg': {'sec': {'καθίστα'}}}
        )

    # IMPER_ACT_CONT_2D
    def test_plhrw(self):
        self.assertDictEqual(
            imp_cont_act('πληρώ'),
            {'pl': {'sec': {'πληρούτε'}}}

        )

    # IMPER_ACT_CONT_2C
    def test_klaiw(self):
        self.assertDictEqual(
            imp_cont_act('κλαίω'),
            {'pl': {'sec': {'κλαίγετε', 'κλαίτε'}}, 'sg': {'sec': {'κλαίγε'}}}

        )

    def test_odhgw(self):
        self.assertDictEqual(
            imp_cont_act('οδηγώ'),
            {'pl': {'sec': {'οδηγάτε', 'οδηγείτε'}}, 'sg': {'sec': {'οδήγα', 'οδήγει'}}}

        )

    def test_lego(self):
        self.assertDictEqual(
            imp_conj_act('λέω'),
            {'pl': {'sec': {'πείτε', 'πέστε'}}, 'sg': {'sec': {'πες'}}}

        )

    def test_katebainw(self):
        self.assertDictEqual(
            imp_conj_act('κατεβαίνω'),
            {'pl': {'sec': {'κατεβείτε'}}, 'sg': {'sec': {'κατέβα'}}}

        )

    def test_parembainw(self):
        self.assertDictEqual(
            imp_conj_act('παρεμβαίνω'),
            {'pl': {'sec': {'παρέμβετε'}}}
        )

    def test_lambanw(self):
        # a stem in -λάβω is no compound of βαίνω
        self.assertDictEqual(
            imp_conj_act('λαμβάνω'),
            {'pl': {'sec': {'λάβετε'}}, 'sg': {'sec': {'λάβε'}}}
        )

    def test_katalabainw(self):
        self.assertDictEqual(
            imp_conj_act('καταλαβαίνω'),
            {'pl': {'sec': {'καταλάβετε'}}, 'sg': {'sec': {'κατάλαβε'}}}
        )

    def test_katapinw(self):
        self.assertDictEqual(
            imp_conj_act('καταπίνω'),
            {'pl': {'sec': {'καταπιείτε'}}, 'sg': {'sec': {'κατάπιε'}}}
        )

    def test_xanaerxomai(self):
        # the dictionary of Triantafyllidis prints the imperative ξαναέλα
        for lemma in ('ξανάρχομαι', 'ξαναέρχομαι'):
            with self.subTest(lemma=lemma):
                self.assertEqual(imp_conj_act(lemma)['sg'], {'sec': {'ξαναέλα'}})
                # the plural of έρχομαι is ελάτε too
                self.assertIn('ξαναελάτε', imp_conj_act(lemma)['pl']['sec'])

    def test_afinw(self):
        # the dictionary of Triantafyllidis: «προστ. άφησε και άσε, πληθ. αφήστε και άστε»
        self.assertDictEqual(
            imp_conj_act('αφήνω'),
            {'sg': {'sec': {'άφησε', 'άσε'}}, 'pl': {'sec': {'αφήστε', 'άστε'}}}
        )

    def test_paraggelnw(self):
        self.assertDictEqual(
            imp_conj_act('παραγγέλνω'),
            {'pl': {'sec': {'παραγγείλτε'}}, 'sg': {'sec': {'παράγγειλε'}}}

        )

class VerbTestImperPass(TestCase):
    def test_skeftomai(self):
        self.assertDictEqual(
            imp_cont_pass('σκέφτομαι'),
            {'pl': {'sec': {'σκέφτεστε'}}, 'sg': {'sec': {'σκέφτου'}}}
        )

    def test_zestainomai(self):
        self.assertDictEqual(
            imp_conj_pass('ζεσταίνω'),
            {'pl': {'sec': {'ζεσταθείτε'}}, 'sg': {'sec': {'ζεστάσου'}}}

        )

    def test_dexomai(self):
        self.assertDictEqual(
            imp_conj_pass('δέχομαι'),
            {'pl': {'sec': {'δεχθείτε', 'δεχτείτε'}}, 'sg': {'sec': {'δέξου'}}}

        )

    def test_verb_antilambanomai_imp(self):
        self.assertDictEqual(
            imp_conj_pass('αντιλαμβάνομαι'),
            {'sg': {'sec': {'αντιλήψου'}}, 'pl': {'sec': {'αντιληφθείτε'}}}
        )

    def test_fovamaiimper(self):
        from modern_greek_inflexion_eee.verb import Verb as VerbEEE
        from modern_greek_inflexion_eee.resources.variables import PRESENT, PASSIVE, IMP
        v = VerbEEE('φοβάμαι')
        imp = v.create_imperfect_forms()[PRESENT][PASSIVE][IMP]
        self.assertDictEqual(imp, {'pl': {'sec': {'φοβάστε', 'φοβείστε'}}})

    def test_briskw(self):
        self.assertDictEqual(
            imp_conj_pass('βρίσκω'),
            {'pl': {'sec': {'βρεθείτε'}}, 'sg': {'sec': set()}}

        )

class VerbTestSayingAndImpersonal(TestCase):
    def test_legomai_has_the_stems_of_legw(self):
        forms = Verb('λέγομαι').all()
        self.assertIn('ειπώθηκα', forms['aorist'][PASSIVE]['ind']['sg']['pri'])
        self.assertIn('ειπωθώ', forms['conjunctive'][PASSIVE]['ind']['sg']['pri'])

    def test_an_impersonal_citation_without_an_imperative(self):
        self.assertNotIn(IMP, Verb('λέγεται').create_conjunctive()[PASSIVE])

    def test_verbs_that_only_end_like_those_in_ow(self):
        # ΛΚΝ: φιλοξενώ, προξενώ and μισώ are Ρ10.9, as οδηγώ (μισώ also has -ιέμαι), not as ξενούμαι or ισούμαι
        for lemma, sec, imp in (
                ('φιλοξενώ', {'φιλοξενείσαι'}, {'φιλοξενείστε'}),
                ('προξενώ', {'προξενείσαι'}, {'προξενείστε'}),
                ('μισούμαι', {'μισείσαι', 'μισιέσαι'}, {'μισείστε', 'μισιέστε'}),
                ('μισώ', {'μισείσαι', 'μισιέσαι'}, {'μισείστε', 'μισιέστε'})):
            with self.subTest(lemma):
                forms = Verb(lemma).create_imperfect_forms()[PRESENT][PASSIVE]
                self.assertEqual(forms['ind']['sg']['sec'], sec)
                self.assertEqual(forms[IMP]['pl']['sec'], imp)

    def test_misoumai_has_the_learned_imperfect_of_misw(self):
        forms = Verb('μισούμαι').all()['paratatikos'][PASSIVE]['ind']
        self.assertIn('μισείτο', forms['sg']['ter'])
        self.assertIn('μισούντο', forms['pl']['ter'])

    def test_an_impersonal_verb_with_several_stems_gets_the_ending_on_each(self):
        for lemma, ter in (('λέγεται', {'ειπωθεί', 'λεχθεί', 'λεχτεί'}),
                           ('αναφλέγεται', {'αναφλεγεί', 'αναφλεχθεί', 'αναφλεχτεί'})):
            with self.subTest(lemma):
                self.assertEqual(Verb(lemma).create_conjunctive()[PASSIVE]['ind']['sg']['ter'], ter)

    def test_an_impersonal_verb_with_several_stems_gets_the_aorist_of_each(self):
        self.assertEqual(Verb('λέγεται').all()['aorist'][PASSIVE]['ind']['sg']['ter'],
                         Verb('λέγομαι').all()['aorist'][PASSIVE]['ind']['sg']['ter'])

    def test_an_impersonal_verb_in_atai_has_the_subjunctive_of_the_personal_verb(self):
        self.assertEqual(Verb('κοιμάται').create_conjunctive()[PASSIVE]['ind']['sg']['ter'],
                         Verb('κοιμάμαι').create_conjunctive()[PASSIVE]['ind']['sg']['ter'])

    def test_a_passive_stem_in_t_has_the_learned_stem_in_th_beside_it(self):
        # the word list has ενταχθώ and εντάχθηκα; verbs with two stems got only the spelling in -χτ-
        forms = Verb('εντάσσομαι').all()
        self.assertIn('ενταχθώ', forms['conjunctive'][PASSIVE]['ind']['sg']['pri'])
        self.assertIn('εντάχθηκα', forms['aorist'][PASSIVE]['ind']['sg']['pri'])
        for lemma, learned in (('εντάσσεται', 'ενταχθεί'), ('αγγίζεται', 'αγγιχθεί')):
            with self.subTest(lemma):
                self.assertIn(learned, Verb(lemma).create_conjunctive()[PASSIVE]['ind']['sg']['ter'])

    def test_an_impersonal_verb_takes_off_the_prefix_as_the_personal_verb_does(self):
        for lemma, personal in (('αποστέλλεται', 'αποστέλλομαι'), ('αποπλέκεται', 'αποπλέκομαι'),
                                ('αντιπαραδίδεται', 'αντιπαραδίδομαι')):
            with self.subTest(lemma):
                self.assertEqual(Verb(lemma).create_conjunctive()[PASSIVE]['ind']['sg']['ter'],
                                 Verb(personal).create_conjunctive()[PASSIVE]['ind']['sg']['ter'])

    def test_an_impersonal_verb_that_takes_off_the_prefix_keeps_its_own_forms(self):
        # released forms, built on the whole word
        forms = Verb('αποστέλλεται').all()
        self.assertIn('αποστάληκε', forms['aorist'][PASSIVE]['ind']['sg']['ter'])
        self.assertIn('εξαίρετο', Verb('εξαίρεται').all()['paratatikos'][PASSIVE]['ind']['sg']['ter'])

    def test_an_impersonal_verb_in_exetai_gets_no_augmented_aorist(self):
        # as for its personal verb in -έχομαι; προσήχθη is the aorist of προσάγω
        for lemma, wrong in (('προσέχεται', 'προσήχθη'), ('καλοδέχεται', 'καλοεδέχθη')):
            with self.subTest(lemma):
                self.assertNotIn(wrong, Verb(lemma).all()['aorist'][PASSIVE]['ind']['sg']['ter'])

    def test_verbs_like_odigo_keep_the_learned_3rd_plural(self):
        for lemma, form in (('φιλοξενώ', 'φιλοξενούντο'), ('φιλοξενούμαι', 'φιλοξενούντο'),
                            ('προξενώ', 'προξενούντο')):
            with self.subTest(lemma):
                self.assertIn(form, Verb(lemma).all()['paratatikos'][PASSIVE]['ind']['pl']['ter'])
