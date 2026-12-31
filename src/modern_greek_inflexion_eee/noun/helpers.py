import re

from modern_greek_accentuation_eee.accentuation import convert_to_monotonic, remove_all_diacritics
from modern_greek_accentuation_eee.resources import vowels
from modern_greek_accentuation_eee.syllabify import count_syllables
from modern_greek_inflexion_eee.resources.variables import GENDERS

# a consonant between two vowels means two syllables or more; count_syllables is slow, so it gets the other words only
_VOWELS = ''.join(vowels)
_POLYSYLLABLE = re.compile(f'[{_VOWELS}][βγδζθκλμνξπρσςτφχψ]+[{_VOWELS}]')


def written_syllables(word: str) -> int:
    """Syllables as written: γριά is two. The library counts a capital Ό or Ά before a vowel (Όη, Άικ) as one, hence lower()."""
    return count_syllables(word.lower(), true_syllabification=False)


def noun_to_monotonic(noun: str) -> str:
    """Monotonic spelling of a noun. One syllable takes no accent (νοῦς -> νους); γριά and τσάι count as two here."""
    noun = convert_to_monotonic(noun, one_syllable_rule=False)
    one_syllable = not _POLYSYLLABLE.search(noun) and written_syllables(noun) == 1
    return remove_all_diacritics(noun) if one_syllable else noun


def forms_to_monotonic(paradigm: dict) -> dict:
    """The declension rules can leave an accent on a form of one syllable (μών): take it off."""
    return {gender: {number: {case: {noun_to_monotonic(form) if form else form for form in forms} for case, forms in cases.items()}
                     for number, cases in numbers.items()}
            for gender, numbers in paradigm.items()}


def capitalize_basic_forms(noun_temp: dict) -> dict:
    for key in noun_temp:
        if key not in [GENDERS, "aklito"]:
            noun_temp[key] = ','.join([f.capitalize() for f in noun_temp[key].split(',')])
    return noun_temp

