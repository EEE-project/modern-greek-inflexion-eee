from unittest import TestCase

from modern_greek_inflexion_eee import Verb
from modern_greek_inflexion_eee.resources.variables import CONJUNCTIVE, IMP, PASSIVE, PL, PRESENT, SEC, SG

# Written out here, not read from resources/verb.py: a cell that is lost there must fail this test.
CELLS = [
    ('αυτοεξευτελίζομαι', CONJUNCTIVE, SG, {'αυτοεξευτελίσου'}),
    ('αυτοεξευτελίζομαι', CONJUNCTIVE, PL, {'αυτοεξευτελιστείτε'}),
    ('αυτοεξορίζομαι', CONJUNCTIVE, SG, {'αυτοεξορίσου'}),
    ('αυτοεξορίζομαι', CONJUNCTIVE, PL, {'αυτοεξοριστείτε'}),
    ('αυτοπροσδιορίζομαι', CONJUNCTIVE, SG, {'αυτοπροσδιορίσου'}),
    ('αυτοπροσδιορίζομαι', CONJUNCTIVE, PL, {'αυτοπροσδιοριστείτε'}),
    ('επαναπροσδιορίζομαι', PRESENT, PL, {'επαναπροσδιορίζεστε'}),
    ('επαναπροσδιορίζομαι', CONJUNCTIVE, SG, {'επαναπροσδιορίσου'}),
    ('επαναπροσδιορίζομαι', CONJUNCTIVE, PL, {'επαναπροσδιοριστείτε'}),
    ('επαναπροσδιορίζω', PRESENT, PL, {'επαναπροσδιορίζεστε'}),
    ('επαναπροσδιορίζω', CONJUNCTIVE, SG, {'επαναπροσδιορίσου'}),
    ('επαναπροσδιορίζω', CONJUNCTIVE, PL, {'επαναπροσδιοριστείτε'}),
    ('πρωτοανακαλύπτομαι', PRESENT, PL, {'πρωτοανακαλύπτεστε'}),
    ('πρωτοανακαλύπτομαι', CONJUNCTIVE, SG, {'πρωτοανακαλύψου'}),
    ('πρωτοανακαλύπτομαι', CONJUNCTIVE, PL, {'πρωτοανακαλυφθείτε', 'πρωτοανακαλυφτείτε'}),
]


class VerbTestPrefixedPassiveImperatives(TestCase):

    def test_prefixed_cells(self):
        for lemma, tense, number, forms in CELLS:
            with self.subTest(lemma=lemma, tense=tense, number=number):
                self.assertEqual(Verb(lemma).all()[tense][PASSIVE][IMP][number][SEC], forms)
