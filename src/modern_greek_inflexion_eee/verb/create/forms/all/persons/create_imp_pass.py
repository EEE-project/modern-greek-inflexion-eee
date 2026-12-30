from modern_greek_inflexion_eee.resources import greek_corpus
from modern_greek_accentuation_eee.accentuation import remove_all_diacritics, put_accent_on_the_penultimate
from modern_greek_accentuation_eee.syllabify import count_syllables


# endings of the passive perfective stem and of the present stem in the regular classes (ΛΚΝ Ρ1-Ρ4, Ρ6, Ρ8, Ρ9)
_regular_stems = (
    (('ωθ',), ('ων',)),
    (('υνθ',), ('υν',)),
    (('υθ',), ('υ',)),
    (('στ', 'σθ'), ('ζ', 'αρ', 'ιρ', 'ου', 'ουγ')),
    (('χτ', 'χθ'), ('ζ', 'σσ', 'ττ', 'κ', 'γ', 'χ', 'χν')),
    (('φτ', 'φθ'), ('β', 'π', 'φ', 'πτ', 'φτ')),
)

# a second aorist does not change the imperative (ΛΚΝ: κόβομαι, στρέφομαι, τρέπομαι Ρ4, πνίγομαι Ρ3, πλήττομαι Ρ2.2)
_second_aorists = {'στραφ': 'στρεψου', 'τραφ': 'θρεψου', 'γραφ': 'γραψου', 'τραπ': 'τρεψου', 'κοπ': 'κοψου',
                   'πνιγ': 'πνιξου', 'πλαγ': 'πληξου', 'πληγ': 'πληξου'}


def _candidates(perf_pass_root: str) -> list[str]:
    if perf_pass_root[-2:] in ['φτ', 'φθ']:
        forms = [perf_pass_root[:-2] + 'ψου']
    elif perf_pass_root[-2:] in ['χτ', 'χθ']:
        forms = [perf_pass_root[:-2] + 'ξου']
    elif perf_pass_root[-2:] in ['στ', 'σθ']:
        forms = [perf_pass_root[:-2] + 'σου']
    elif perf_pass_root[-3:] in ['ευτ', 'αυτ']:
        forms = [perf_pass_root[:-2] + 'ψου', perf_pass_root[:-1] + 'σου']
    elif perf_pass_root[-1] == 'θ':
        forms = [perf_pass_root[:-1] + 'σου']
    else:
        forms = []
    return [put_accent_on_the_penultimate(remove_all_diacritics(form)) for form in forms]


def create_imp_pass(perf_pass_root: str) -> list[str]:
    """
    For use with deponent verbs
    :param perf_pass_root: perfect passive root
    :return: passive imperatives 2nd person singular that the corpus holds
    """
    # useful for deponentia

    return [form for form in _candidates(perf_pass_root) if form in greek_corpus and count_syllables(form) > 1]


def create_regular_imp_pass(pres_form: str, perf_pass_root: str) -> set[str]:
    """
    The passive imperative by the class of the verb, for a verb whose own form is not in the corpus
    :param pres_form: 1st person sg present
    :param perf_pass_root: perfect passive root
    :return: passive imperatives 2nd person singular, an empty set for a verb outside the regular classes
    """
    for second_aorist, imperative in _second_aorists.items():
        if perf_pass_root.endswith(second_aorist):
            return {put_accent_on_the_penultimate(perf_pass_root.removesuffix(second_aorist) + imperative)}

    forms = _candidates(perf_pass_root)
    present_stem = remove_all_diacritics(pres_form).removesuffix('ω').removesuffix('ομαι')
    if present_stem.endswith(('ευ', 'αυ')):
        return {form for form in forms if form[:-2] + 'ω' in greek_corpus} or set(forms[-1:])
    if pres_form.endswith(('ώ', 'άω', 'ούμαι', 'ιέμαι', 'άμαι', 'ώμαι')):
        regular = perf_pass_root.endswith(('ηθ', 'εθ', 'στ', 'σθ', 'χτ', 'χθ'))
    else:
        regular = any(perf_pass_root.endswith(perfective) and present_stem.endswith(present)
                      for perfective, present in _regular_stems)
    return set(forms) if regular else set()
