from modern_greek_inflexion_eee.resources import greek_pattern
from modern_greek_inflexion_eee.resources.prefixes import prefixes_before_augment, prefixes_detachable, \
    prefixes_detachable_weak
from modern_greek_inflexion_eee.resources.typing import basic_forms_type
from modern_greek_inflexion_eee.verb.create.forms.basic.create_basic_aorist_forms import create_basic_aorist_forms
from modern_greek_inflexion_eee.verb.create.forms.basic.create_basic_conjunctive_forms import create_basic_conjunctive_forms
from modern_greek_inflexion_eee.verb.create.forms.basic.create_basic_paratatikos_forms import create_basic_paratatikos_forms
from modern_greek_inflexion_eee.verb.create.forms.basic.create_basic_present_forms import create_basic_present_forms
from modern_greek_inflexion_eee.verb.create.forms.basic.participles.create_aorist_participles import \
    create_active_aorist_participle, create_passive_aorist_participle
from modern_greek_inflexion_eee.verb.create.forms.basic.participles.create_passive_perfect_participle import \
    create_passive_perfect_participle
from modern_greek_inflexion_eee.verb.create.forms.basic.participles.create_present_active_participle import \
    create_present_active_participle
from modern_greek_inflexion_eee.verb.create.forms.basic.participles.create_present_active_participle_arch import \
    create_present_active_participle_arch
from modern_greek_inflexion_eee.verb.create.forms.basic.participles.create_present_passive_participle import \
    create_present_passive_participle
from modern_greek_inflexion_eee.verb.helpers import update_forms_with_prefix
from modern_greek_accentuation_eee.accentuation import remove_diaer, put_accent_on_the_penultimate, \
    put_accent_on_the_antepenultimate, where_is_accent, put_accent_on_the_ultimate
from modern_greek_accentuation_eee.syllabify import count_syllables
from modern_greek_accentuation_eee.augmentify import deaugment_past_form
from modern_greek_inflexion_eee.resources.verb import para_detachable_never, para_detachable_only
from modern_greek_inflexion_eee.resources import greek_corpus
from modern_greek_inflexion_eee.resources.verb import irregular_passive_roots, listed_passive_types
from modern_greek_inflexion_eee.resources.variables import ACTIVE, PASSIVE, MODAL, AORIST, PRESENT, PARATATIKOS, \
    CONJUNCTIVE, ACT_PRES_PARTICIPLE, ARCH_ACT_PRES_PARTICIPLE, PASSIVE_PERFECT_PARTICIPLE, ACTIVE_AORIST_PARTICIPLE, \
    PASSIVE_AORIST_PARTICIPLE, PASS_PRES_PARTICIPLE, PRES_CONJUGATION
from modern_greek_inflexion_eee.exceptions import NotLegalVerbException, NotInGreekException


def takes_off_para(pres_form: str, para: bool) -> bool:
    """Whether 'παρα' comes off as a free prefix, so that the rest is inflected on its own."""
    return pres_form in para_detachable_only or (
            para and pres_form.startswith('παρα') and pres_form not in para_detachable_never)


def detach_prefixes(pres_form: str) -> list[tuple[list[str], str]]:
    """
    Detach the prefixes that do not change the inflection of the verb
    :param pres_form: 1st person sg present
    :return: for each prefix, the outermost first: [the prefix before a consonant, before a vowel], the verb without it
    """
    detached = []
    # weak: very frequent verbs, mostly two syllables, have their own inflection or a possible internal augment
    for prefixes, min_syll in ((prefixes_detachable, 2), (prefixes_detachable_weak, 3)):
        for pref in prefixes:
            if pres_form.startswith(pref):
                without_prefix = remove_diaer(pres_form.replace(pref, ''))
                num_syll = count_syllables(without_prefix, true_syllabification=False)
                if without_prefix.endswith('αι'):
                    num_syll -= 1
                if num_syll >= min_syll and without_prefix in greek_corpus:
                    detached.append(([pref, prefixes[pref]], without_prefix))
                    pres_form = without_prefix

    return detached


def create_all_basic_forms(pres_form: str, para: bool = False, detach_impersonal: bool = False) -> basic_forms_type:
    """
    This function creates all basic verbal forms
    :param pres_form: 1st person sg present
    :param para: there is a problem with prefix para, which can mean different things and so a verb prefixed with it can mean
    either "too much", and "from above". In the first instance it is fully detachable and a verb is conjugated
    as if it was a root verb, in the second instance the perfective tense can be different and also augment is handled
    differently. So I will add a flag 'para', so that if false it can be conjugated as a simple verb, if true, as
    a detachable verb
    :return: a dictionary with keys PRESENT, CONJUNCTIVE, AORIST, PARATATIKOS, PASSIVE_PERFECT_PARTICIPLE and other types
    of participles, MODAL (boolean) and PRES_CONJUGATION.
    Modals are given in 3rd person, alternative formse are separated by coma,
    passive participles on menos are given only in masc separated by coma,
    other participles are given in basic forma (str "masc/fem/neut")

    :param detach_impersonal: take the learned prefix off an impersonal citation too (used by this function itself)
    """
    if not greek_pattern.match(pres_form):
        raise NotInGreekException

    if pres_form not in greek_corpus and pres_form[-2:] == 'άω':
        pres_form = pres_form[:-2] + 'ώ'

    if not pres_form or (pres_form[-1] not in ['ω', 'ώ']
                         and pres_form[-2:] not in ['ει', 'εί']
                         and pres_form[-3:] not in ['ται', 'μαι']) \
            or pres_form[-4:] == 'νται' \
            or pres_form not in greek_corpus:
        raise NotLegalVerbException

    lemma = pres_form

    # prefixes
    """ 
    common logia verbs that create all the archaic forms also when prefixed 
    """
    archaic_detachable = ['καίω', 'επενδύω', 'εκδύω', 'λύω', 'δεικνύω', 'ζευγνύω', 'νέμω', 'πέμπω', 'λάμπω', 'τρέπω',
                          'ελκύω', 'σβεννύω', 'πτύω', 'συμπηγνύω', 'ρρέω', 'ρέω', 'στέλλω', 'βάλλω', 'πλέκομαι',
                          'μέλπω', 'βαίνω', 'τέμνω', 'σπέρνω', 'σπείρω', 'αίρω', 'δίδομαι', 'δίδω', 'στέλλομαι',
                          'στέκομαι','τρέπομαι', 'αίρομαι', 'καθιστώ', 'καθίσταμαι', 'υφίσταμαι', 'κρέμαμαι',
                          'ίπταμαι', 'προσαρτώ', 'βιώ', 'επιμελούμαι', 'απολογούμαι', 'πυροδοτούμαι', 'επείγει',
                          'υφαίνω', 'υπάρχω']

    """
    there is a problem with prefix para, which can mean different things and so a verb prefixed with it can mean
    either "too much", and "from above". In the first instance it is fully detachable and a verb is conjugated
    as if it was a root verb, in the second instance the perfective tense can be different and also augment is handled 
    differently. So I will add a flag 'para', so that if false it can be conjugated as a simple verb, if true, as
    a detachable verb
    """

    prefix = []
    outer_prefixes = []  # detached before prefix, outermost first

    """
        verbs that conditionally can be detached from their prefixes, mostly of logia descend
    """

    impersonal_detaches = False  # an impersonal citation of a verb that takes its prefix off (αποστέλλεται)

    for pref in prefixes_before_augment:
        if pres_form.startswith(pref):

            without_prefix = remove_diaer(pres_form.replace(pref, ''))

            # εγκαθίσταται takes εγκαταστάθηκε; επαίρεται takes nothing from αίρομαι (ΛΚΝ: mostly the present stem)
            impersonal = lemma != 'επαίρεται' and (
                without_prefix == 'καθίσταται'
                or without_prefix.endswith('εται') and without_prefix[:-4] + 'ομαι' in archaic_detachable)
            impersonal_detaches |= impersonal
            if without_prefix in archaic_detachable or impersonal and detach_impersonal:
                prefix = [pref, prefixes_before_augment[pref]]

                pres_form = without_prefix

    if takes_off_para(pres_form, para):
        prefix = ['παρα', 'παρα']
        pres_form = pres_form[4:]

    elif not prefix:
        detached = detach_prefixes(pres_form)
        if detached:
            outer_prefixes = [outer for outer, _ in detached[:-1]]
            prefix, pres_form = detached[-1]

    verb_temp = {}

    # defaults
    # deponentia
    not_deponens = True
    deponens = False
    only_active = False
    modal_act = False
    modal_med = False

    if 'μαι' == pres_form[-3:] and pres_form not in ['είμαι', 'παραείμαι']:

        deponens = True
        not_deponens = False

    elif pres_form[-2:] in ['ει', 'εί']:
        modal_act = True
        not_deponens = False
    elif pres_form[-3:] == 'ται':
        modal_med = True
        not_deponens = False

    modal = modal_act or modal_med

    # presens
    has_passive = False
    present_basic, pres_conjugation, root, only_active = create_basic_present_forms(pres_form, deponens=deponens,
                                                                                    not_deponens=not_deponens,
                                                                                    only_active=only_active,
                                                                                    modal_act=modal_act,
                                                                                    modal_pass=modal_med)

    verb_temp[PRES_CONJUGATION] = pres_conjugation

    if pres_form[:-1] in irregular_passive_roots:
        only_active = False

    pres_act = pres_pass = None
    try:
        pres_act, pres_pass = present_basic.split('/')
        pres_act = pres_act.split(',')
        pres_pass = pres_pass.split(',')
    except ValueError:
        if present_basic[-1] in ['ω', 'ώ'] or present_basic[-2:] in ['ει', 'εί'] or present_basic in ['είμαι',
                                                                                                      'παραείμαι']:
            pres_act = present_basic.split(',')
        elif present_basic[-3:] in ['μαι', 'ται']:
            pres_pass = present_basic.split(',')

    verb_temp[PRESENT] = {}
    if pres_act:
        verb_temp[PRESENT][ACTIVE] = set(pres_act)
    if pres_pass:
        verb_temp[PRESENT][PASSIVE] = set(pres_pass)
        has_passive = set(pres_pass)

    # μέλλοντας και υποτακτική

    conjunctive_basic_forms, perf_root, act_root, passive_root = \
        create_basic_conjunctive_forms(pres_form,
                                       pres_conjugation,
                                       root,
                                       deponens=deponens,
                                       not_deponens=not_deponens,
                                       only_active=only_active,
                                       modal_act=modal_act,
                                       modal_pass=modal_med)

    if conjunctive_basic_forms:

        verb_temp[CONJUNCTIVE] = {}
        conjunctive_act, conjunctive_pass = conjunctive_basic_forms.split('/')

        conjunctive_act = conjunctive_act.split(',')
        conjunctive_pass = conjunctive_pass.split(',')

        if conjunctive_act and conjunctive_act[0]:
            verb_temp[CONJUNCTIVE][ACTIVE] = set(conjunctive_act)
        if conjunctive_pass and conjunctive_pass[0]:
            verb_temp[CONJUNCTIVE][PASSIVE] = set(conjunctive_pass)

    # aorist

    aorist_basic_forms = create_basic_aorist_forms(pres_form, act_root, passive_root, deponens=deponens,
                                                   not_deponens=not_deponens, modal_act=modal_act, modal_pass=modal_med)

    aorist_active = []
    if aorist_basic_forms:
        verb_temp[AORIST] = {}
        aorist_active, aorist_passive = aorist_basic_forms.split('/')
        # some compoundse move accent or dont use augment
        aorist_active = aorist_active.split(',')

        aorist_passive = aorist_passive.split(',')
        if aorist_active and aorist_active[0]:
            verb_temp[AORIST][ACTIVE] = set(aorist_active)
        if aorist_passive and aorist_passive[0]:
            verb_temp[AORIST][PASSIVE] = set(aorist_passive)

    # paratatikos

    paratatikos_basic_forms = create_basic_paratatikos_forms(pres_form, root, pres_conjugation, deponens=deponens,
                                                             not_deponens=not_deponens, modal_act=modal_act,
                                                             modal_med=modal_med, has_passive=has_passive)
    paratatikos_active = []
    if paratatikos_basic_forms:
        paratatikos_active, paratatikos_passive = paratatikos_basic_forms.split('/')
        paratatikos_active = paratatikos_active.split(',')
        paratatikos_passive = paratatikos_passive.split(',')

        verb_temp[PARATATIKOS] = {}
        if paratatikos_active and paratatikos_active[0]:
            verb_temp[PARATATIKOS][ACTIVE] = set(paratatikos_active)
        if paratatikos_passive and paratatikos_passive[0]:
            verb_temp[PARATATIKOS][PASSIVE] = set(paratatikos_passive)

    # pres_part_act

    present_participle_active = create_present_active_participle(pres_form, root, pres_conjugation)

    if present_participle_active and not modal:
        verb_temp[ACT_PRES_PARTICIPLE] = set(present_participle_active.split(','))

    # archaic praes part act

    present_participle_active_archaic = create_present_active_participle_arch(pres_form, root, pres_conjugation)

    if present_participle_active_archaic and not modal and not para:
        verb_temp[ARCH_ACT_PRES_PARTICIPLE] = set(present_participle_active_archaic.split(','))

    # pres part pass

    present_participle_passive = create_present_passive_participle(pres_form, root, pres_conjugation)

    if present_participle_passive and not modal and not para:
        verb_temp[PASS_PRES_PARTICIPLE] = set(present_participle_passive.split(','))

    # passive_perfect_participles

    if (PASSIVE_PERFECT_PARTICIPLE in verb_temp and
            verb_temp[PASSIVE_PERFECT_PARTICIPLE][-2:] in ['άς', 'άν'] and not modal and not para):
        # correcting improper categorization of part on an

        verb_temp[ACTIVE_AORIST_PARTICIPLE] = {act_root + 'άς/' + act_root + 'άσα/' + act_root + 'άν'}
        verb_temp[PASSIVE_PERFECT_PARTICIPLE] = {''}

    passive_perfect_participles = create_passive_perfect_participle(pres_form, root, act_root, passive_root)

    if passive_perfect_participles and not modal and not para:
        verb_temp[PASSIVE_PERFECT_PARTICIPLE] = set(passive_perfect_participles.split(','))

    # active aorist participle

    if act_root and not modal and not para:

        active_aorist_participle = create_active_aorist_participle(root, act_root)
        if active_aorist_participle:
            verb_temp[ACTIVE_AORIST_PARTICIPLE] = set(active_aorist_participle.split(','))

    # passive aorist participle
    if passive_root and not modal and not para:

        participles = set()
        for p_root in passive_root.split(','):
            participle = create_passive_aorist_participle(p_root)
            if participle:
                participles.add(participle)

        # passive_aorist_participle = create_passive_aorist_participle(passive_root)
        if participles:
            verb_temp[PASSIVE_AORIST_PARTICIPLE] = participles

    verb_temp[MODAL] = modal_act or modal_med

    if prefix:

        verbs_temp_updated = update_forms_with_prefix(verb_temp, prefix)
        verb_temp = verbs_temp_updated
        """
        now we must deal with augment
        """
        try:
            # aorist
            aorist_active_cmp = verb_temp[AORIST][ACTIVE]
            alt_aorists = list(aorist_active_cmp)
            alt_aorists.extend(
                [put_accent_on_the_antepenultimate(prefix[0] + deaugment_past_form(f, pres_form)) for f in
                 aorist_active])
            alt_aorists.extend([put_accent_on_the_antepenultimate(f) for f in alt_aorists])

            alt_aorist_active = [f for f in alt_aorists if f in greek_corpus]
            if alt_aorist_active:
                verb_temp[AORIST][ACTIVE] = set(alt_aorist_active)
        except KeyError:
            pass
        try:
            # paratatikos
            paratatikos_active_cmp = verb_temp[PARATATIKOS][ACTIVE]
            alt_paratatikos = list(paratatikos_active_cmp)
            alt_paratatikos.extend(
                [put_accent_on_the_antepenultimate(prefix[0] + deaugment_past_form(f, pres_form)) for f in
                 paratatikos_active])

            alt_paratatikos_active = [f for f in alt_paratatikos if f in greek_corpus]
            if alt_paratatikos_active:
                verb_temp[PARATATIKOS][ACTIVE] = set(alt_paratatikos_active)

            subjunctive_active = verb_temp[CONJUNCTIVE][ACTIVE]
            moved_accent = [put_accent_on_the_penultimate(f) for f in subjunctive_active]

            alt_subjunctive_active = [f for f in moved_accent if f in greek_corpus]
            if alt_subjunctive_active:
                verb_temp[CONJUNCTIVE][ACTIVE] = set(alt_subjunctive_active)
        except KeyError:
            pass
        try:
            # participles
            participles = list(verb_temp[ARCH_ACT_PRES_PARTICIPLE])[0].split('/')
            if not where_is_accent(participles[0]):
                accented_participles = []
                for p in participles:
                    if not where_is_accent(p):
                        accented_participles.append(put_accent_on_the_ultimate(p))
                    else:
                        accented_participles.append(p)
                verb_temp[ARCH_ACT_PRES_PARTICIPLE] = {'/'.join(accented_participles)}
        except KeyError:
            pass

    if prefix and pres_form in ('καθιστώ', 'καθίσταμαι', 'καθίσταται') and prefix[0] not in prefixes_detachable:
        # only the compounds have the passive -κατασταθ- (ΛΚΝ: εγκαταστάθηκα); καθιστώ itself has only κατέστη
        modal = pres_form.endswith('ται')
        for tense, form in ((CONJUNCTIVE, 'κατασταθεί' if modal else 'κατασταθώ'),
                            (AORIST, 'καταστάθηκε' if modal else 'καταστάθηκα')):
            verb_temp.setdefault(tense, {}).setdefault(PASSIVE, set()).add(prefix[0] + form)

    if pres_form == 'όψομαι':
        del verb_temp[PARATATIKOS]

    for outer in reversed(outer_prefixes):
        verb_temp = update_forms_with_prefix(verb_temp, outer)

    if lemma in listed_passive_types:
        verb_temp[PRESENT][PASSIVE], verb_temp[PARATATIKOS][PASSIVE] = map(set, listed_passive_types[lemma])

    if impersonal_detaches and not detach_impersonal:
        # it keeps its own forms and also gets the subjunctive and aorist of the verb without the prefix
        detached = create_all_basic_forms(lemma, para, detach_impersonal=True)
        for tense in (CONJUNCTIVE, AORIST):
            for voice, forms in detached.get(tense, {}).items():
                cell = verb_temp.setdefault(tense, {})
                cell[voice] = cell.get(voice, set()) | forms

    return verb_temp
