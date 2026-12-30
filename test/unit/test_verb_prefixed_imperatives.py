from unittest import TestCase
from unittest.mock import patch

from modern_greek_inflexion_eee import Verb
from modern_greek_inflexion_eee.resources.variables import ACTIVE, CONJUNCTIVE, IMP, PASSIVE, PL, PRESENT, SEC, SG

CELLS = [
    ('αυτοεξευτελίζομαι', CONJUNCTIVE, SG, {'αυτοεξευτελίσου'}),
    ('αυτοεξευτελίζομαι', CONJUNCTIVE, PL, {'αυτοεξευτελισθείτε', 'αυτοεξευτελιστείτε'}),
    ('αυτοεξορίζομαι', CONJUNCTIVE, SG, {'αυτοεξορίσου'}),
    ('αυτοεξορίζομαι', CONJUNCTIVE, PL, {'αυτοεξορισθείτε', 'αυτοεξοριστείτε'}),
    ('αυτοπροσδιορίζομαι', CONJUNCTIVE, SG, {'αυτοπροσδιορίσου'}),
    ('αυτοπροσδιορίζομαι', CONJUNCTIVE, PL, {'αυτοπροσδιορισθείτε', 'αυτοπροσδιοριστείτε'}),
    ('επαναπροσδιορίζομαι', PRESENT, PL, {'επαναπροσδιορίζεστε'}),
    ('επαναπροσδιορίζομαι', CONJUNCTIVE, SG, {'επαναπροσδιορίσου'}),
    ('επαναπροσδιορίζομαι', CONJUNCTIVE, PL, {'επαναπροσδιορισθείτε', 'επαναπροσδιοριστείτε'}),
    ('επαναπροσδιορίζω', PRESENT, PL, {'επαναπροσδιορίζεστε'}),
    ('επαναπροσδιορίζω', CONJUNCTIVE, SG, {'επαναπροσδιορίσου'}),
    ('επαναπροσδιορίζω', CONJUNCTIVE, PL, {'επαναπροσδιορισθείτε', 'επαναπροσδιοριστείτε'}),
    ('πρωτοανακαλύπτομαι', PRESENT, PL, {'πρωτοανακαλύπτεστε'}),
    ('πρωτοανακαλύπτομαι', CONJUNCTIVE, SG, {'πρωτοανακαλύψου'}),
    ('πρωτοανακαλύπτομαι', CONJUNCTIVE, PL, {'πρωτοανακαλυφθείτε', 'πρωτοανακαλυφτείτε'}),
]


class VerbTestPrefixedPassiveImperatives(TestCase):

    def test_prefixed_cells(self):
        for lemma, tense, number, forms in CELLS:
            with self.subTest(lemma=lemma, tense=tense, number=number):
                self.assertEqual(Verb(lemma).all()[tense][PASSIVE][IMP][number][SEC], forms)


# the prefix on the imperative of the verb without it; dictionaries print ξαναπές, ξαναβρές and ξαναμπές
ACTIVE_CELLS = [
    ('ξαναλέω', 'ξαναπές'),
    ('ξαναβρίσκω', 'ξαναβρές'),
    ('ξαναμπαίνω', 'ξαναμπές'),
    ('ξανακατεβαίνω', 'ξανακατέβα'),
    ('παραπίνω', 'παραπιές'),
    ('παραλέω', 'παραπές'),
    ('ξεροκαταπίνω', 'ξεροκατάπιε'),
]


class VerbTestPrefixedActiveImperatives(TestCase):

    def test_singular_from_the_verb_without_the_prefix(self):
        for lemma, form in ACTIVE_CELLS:
            with self.subTest(lemma=lemma):
                self.assertEqual(Verb(lemma).all()[CONJUNCTIVE][ACTIVE][IMP][SG][SEC], {form})

    def test_para_comes_off_only_when_asked(self):
        self.assertEqual(Verb('παραβλέπω', para=True).create_conjunctive()[ACTIVE][IMP][SG][SEC], {'παραδές'})
        self.assertEqual(Verb('παραβλέπω').create_conjunctive()[ACTIVE][IMP][SG][SEC], {'παράβλεψε'})

    def test_no_singular_when_the_verb_without_the_prefix_has_none(self):
        # συμβαίνω has no singular
        self.assertEqual(Verb('ξανασυμβαίνω').create_conjunctive()[ACTIVE][IMP][SG][SEC], set())

    def test_no_empty_cell_for_a_verb_that_gets_no_singular(self):
        self.assertNotIn(SG, Verb('παρεμβαίνω').create_conjunctive()[ACTIVE][IMP])

    def test_nothing_from_a_base_outside_the_word_list(self):
        with patch('modern_greek_inflexion_eee.verb.greek_corpus', set()):
            self.assertEqual(Verb('παραλέω').create_conjunctive()[ACTIVE][IMP][SG][SEC], set())
