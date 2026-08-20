from modern_greek_accentuation_eee.accentuation import is_accented
from modern_greek_accentuation_eee.syllabify import modern_greek_syllabify

from modern_greek_inflexion_eee.resources import greek_corpus, PASSIVE, CON1_ACT_MODAL, CON2_ACT_MODAL, CON2A_ACT, ACTIVE
from modern_greek_inflexion_eee.resources.typing import presentConjugationType
from modern_greek_inflexion_eee.resources.verb import deponens_with_active_perf_forms
from modern_greek_inflexion_eee.verb.create import create_regular_perf_root


def _suffixed_stems(stems: str, plain: str, accented: str) -> str:
    """Build forms from possibly comma-separated stems, using the accented
    suffix variant when the plain one leaves the penultimate syllable unaccented."""
    forms = []
    for stem in stems.split(','):
        form = stem + plain
        syllables = modern_greek_syllabify(form)
        if len(syllables) > 1 and not is_accented(syllables[-2]):
            form = stem + accented
        forms.append(form)
    return ','.join(forms)


def create_basic_conjunctive_forms(pres_form: str,
                                   pres_conjugation: presentConjugationType,
                                   root: str,
                                   deponens: bool = False,
                                   not_deponens: bool = True,
                                   only_active: bool = False,
                                   modal_act: bool = False,
                                   modal_pass: bool = False) -> tuple[str, str, str, str]:

    """
    This function creates conjunctive basic forms
    :param pres_form: 1st person sg present simple
    :param pres_conjugation: present conjugation type
    :param root: present tense stem
    :param deponens: if deponens set to True
    :param not_deponens: if not deponens set to True
    :param only_active: if a verb creates only active forms, set to True
    :param modal_act: if modal active, set to True
    :param modal_pass: if modal passive, set to True
    :return: a four element tuple: conjunctive_basic_forms, perf_root, act_root, passive_root
    """
    conjunctive_basic_forms = ''
    perf_root = ''
    act_root, passive_root = '', ''
    active_perf_form = passive_perf_form = ''

    if not_deponens:

        act_root = create_regular_perf_root(pres_form, voice=ACTIVE,
                                            pres_conjugation=pres_conjugation, root=root)

        if not only_active:
            passive_root = create_regular_perf_root(pres_form, voice=PASSIVE,
                                                    pres_conjugation=pres_conjugation, root=root)

        if act_root:
            active_perf_form = _suffixed_stems(act_root, 'ω', 'ώ')

        if not only_active:

            if passive_root:

                if ',' in passive_root:
                    passive_perf_forms = []
                    for stem in passive_root.split(','):
                        passive_perf_form = stem + 'ώ'
                        passive_perf_forms.append(passive_perf_form)
                    passive_perf_form = ','.join(passive_perf_forms)
                else:
                    passive_perf_form = passive_root + 'ώ'

                    if passive_root[-1] == 'τ' and (
                            passive_root + 'ώ' in greek_corpus or passive_root + 'εί') \
                            and (passive_root[:-1] + 'θώ' in greek_corpus or passive_root[:-1] + 'θεί' in greek_corpus):
                        passive_perf_form = passive_perf_form + ',' + passive_root[:-1] + 'θώ'
                        passive_root = passive_root + ',' + passive_root[:-1] + 'θ'
                    elif passive_root[-1] == 'τ' and (
                            passive_root[:-1] + 'θώ' in greek_corpus or passive_root[:-1] + 'θεί' in greek_corpus):
                        passive_perf_form = passive_root[:-1] + 'θώ'
                        passive_root = passive_root[:-1] + 'θ'

        conjunctive_basic_forms = active_perf_form + '/' + passive_perf_form

    elif deponens:

        passive_root = create_regular_perf_root(pres_form, voice=PASSIVE, pres_conjugation=pres_conjugation, root=root)

        if passive_root:
            if ',' in passive_root:

                passive_perf_forms = []
                for stem in passive_root.split(','):

                    passive_perf_form = stem + 'ώ'

                    if is_accented(stem):
                        passive_perf_form = stem + 'ω'

                    passive_perf_forms.append(passive_perf_form)

                passive_perf_form = ','.join(passive_perf_forms)
            else:
                passive_perf_form = passive_root + 'ώ'
                # check accent
                if is_accented(passive_root):
                    passive_perf_form = passive_root + 'ω'
                if passive_root[-1] == 'τ':

                    if passive_root[:-1] + 'θώ' in greek_corpus or passive_root[:-1] + 'θεί' in greek_corpus:
                        passive_root = passive_root + ',' + passive_root[:-1] + 'θ'

                        passive_perf_form = passive_perf_form + ',' + passive_perf_form[:-2] + 'θώ'

            conjunctive_basic_forms = '/' + passive_perf_form

            if pres_form[-7:] in deponens_with_active_perf_forms:
                act_root = passive_root
                passive_root = None
                conjunctive_basic_forms = passive_perf_form + '/'

    elif modal_act:
        # A contracted -άω verb cited modally (e.g. φυσάει, reclassified to
        # CON2A_ACT by recognize_active_non_past_conjugation's own
        # contracted-citation recursion) needs its 1st-person -άω citation
        # reconstructed, the same way CON1/CON2 modal citations reconstruct
        # theirs (root + suffix below is that reconstructed citation).
        modal_suffix = {CON1_ACT_MODAL: 'ω', CON2_ACT_MODAL: 'ώ', CON2A_ACT: 'άω'}.get(pres_conjugation)
        if modal_suffix:
            act_root = create_regular_perf_root(root + modal_suffix, voice=ACTIVE, pres_conjugation=pres_conjugation, root=root)

        if act_root:
            # act_root can be comma-separated (CON2A_ACT modal verbs, e.g.
            # φυσάει, genuinely have competing σ/ξ aorist stems -- CON1/CON2
            # modal verbs have only ever produced a single stem here, so
            # splitting unconditionally doesn't change their behavior.
            active_perf_form = _suffixed_stems(act_root, 'ει', 'εί')

        conjunctive_basic_forms = active_perf_form + '/'

    elif modal_pass:
        perf_root = None
        if pres_form[-4:] == 'εται':
            perf_root = create_regular_perf_root(root + 'ομαι', PASSIVE,
                                                 pres_conjugation=pres_conjugation, root=root)
            if perf_root and perf_root + 'εί' not in greek_corpus:
                perf_root = create_regular_perf_root(root + 'μαι', PASSIVE,
                                                     pres_conjugation=pres_conjugation, root=root)
        elif pres_form[-5:] == 'είται':
            perf_root = create_regular_perf_root(root + 'ούμαι', PASSIVE,
                                                 pres_conjugation=pres_conjugation, root=root)
        elif pres_form[-4:] == 'άται':
            perf_root = create_regular_perf_root(root + 'άμαι', PASSIVE,
                                                 pres_conjugation=pres_conjugation, root=root)
            if perf_root and perf_root + 'εί' not in greek_corpus:
                perf_root = create_regular_perf_root(root + 'ώμαι', PASSIVE,
                                                     pres_conjugation=pres_conjugation, root=root)
        elif pres_form[-4:] == 'αται':
            perf_root = create_regular_perf_root(root + 'αμαι', PASSIVE,
                                                 pres_conjugation=pres_conjugation, root=root)
        elif pres_form[-3:] == 'ται':
            perf_root = create_regular_perf_root(root + 'μαι', PASSIVE,
                                                 pres_conjugation=pres_conjugation, root=root)
        passive_root = perf_root

        if perf_root:
            conjunctive_basic_forms = '/' + passive_root + 'εί'

    return conjunctive_basic_forms, perf_root, act_root, passive_root
