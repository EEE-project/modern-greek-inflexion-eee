from unittest import TestCase

from modern_greek_inflexion_eee import Verb
from modern_greek_inflexion_eee.resources.variables import ACTIVE, AORIST, IND, PL, PRI, SEC, SG, TER

# Verbs from which the engine detaches two prefixes, with the outer one. The inner verb is the rest of the word.
OUTER_PREFIX = {
    'αλληλοεξυπηρετούμαι': 'αλληλο',
    'αυτοανακηρυχτώ': 'αυτο',
    'αυτοανακηρύσσομαι': 'αυτο',
    'αυτοεξευτελίζομαι': 'αυτο',
    'αυτοεξορίζομαι': 'αυτο',
    'αυτοεξοριστώ': 'αυτο',
    'αυτοεξυπηρετηθώ': 'αυτο',
    'αυτοεξυπηρετούμαι': 'αυτο',
    'αυτοπροσδιορίζομαι': 'αυτο',
    'επαναπροσδιορίζομαι': 'επανα',
    'επαναπροσδιορίζω': 'επανα',
    'επαναπροσδιορίσω': 'επανα',
    'επαναπροσδιοριστώ': 'επανα',
    'επαναπροσελκύομαι': 'επανα',
    'επαναπροσελκύω': 'επανα',
    'επαναπροσλαμβάνομαι': 'επανα',
    'επαναπροσλαμβάνω': 'επανα',
    'καλοβαριοπροικίζομαι': 'καλο',
    'καλοεξετάζω': 'καλο',
    'ξαναανακαλυφθώ': 'ξανα',
    'ξαναανακαλύπτομαι': 'ξανα',
    'ξαναανακαλύπτω': 'ξανα',
    'ξαναανακαλύψω': 'ξανα',
    'ξαναεπαναφέρομαι': 'ξανα',
    'πρωτοανακαλύπτομαι': 'πρωτο',
    'υπερεκπληρώνω': 'υπερ',
    'υπερεκτιμάω': 'υπερ',
    'υπερεκτιμήσω': 'υπερ',
    'υπερεκτιμηθώ': 'υπερ',
    'υπερεξογκώνομαι': 'υπερ',
}


def flat(forms):
    """Every form of a paradigm, the participles (masc/fem/neut) one by one."""
    for value in forms.values():
        if isinstance(value, dict):
            yield from flat(value)
        else:
            for form in value:
                yield from form.split('/')


def with_prefix(outer, forms):
    """The same paradigm with the outer prefix on every form."""
    return {key: with_prefix(outer, value) if isinstance(value, dict) else {outer + form for form in value}
            for key, value in forms.items()}


class VerbTestTwoPrefixes(TestCase):

    def test_every_form_keeps_the_outer_prefix(self):
        for lemma, outer in OUTER_PREFIX.items():
            with self.subTest(lemma=lemma):
                forms = set(flat(Verb(lemma).all()))
                self.assertIn(lemma, forms)
                self.assertEqual({form for form in forms if not form.startswith(outer)}, set())

    def test_aorist_is_the_aorist_of_the_inner_verb(self):
        for lemma, outer in OUTER_PREFIX.items():
            with self.subTest(lemma=lemma):
                self.assertEqual(Verb(lemma).all()[AORIST], with_prefix(outer, Verb(lemma[len(outer):]).all()[AORIST]))

    def test_plural_drops_the_augment_after_the_inner_prefix(self):
        aorist = Verb('επαναπροσλαμβάνω').all()[AORIST][ACTIVE][IND]
        self.assertEqual(aorist[SG][PRI], {'επαναπροσέλαβα'})
        self.assertEqual(aorist[PL], {PRI: {'επαναπροσλάβαμε'}, SEC: {'επαναπροσλάβατε'},
                                      TER: {'επαναπροσέλαβαν', 'επαναπροσλάβανε'}})
