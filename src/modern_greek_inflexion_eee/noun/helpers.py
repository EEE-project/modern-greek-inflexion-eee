from modern_greek_accentuation_eee.accentuation import convert_to_monotonic, remove_all_diacritics
from modern_greek_accentuation_eee.syllabify import count_syllables
from modern_greek_inflexion_eee.resources.variables import GENDERS


def noun_to_monotonic(noun: str) -> str:
    """Monotonic spelling of a noun. One syllable takes no accent (νοῦς -> νους); γριά and τσάι count as two here."""
    noun = convert_to_monotonic(noun, one_syllable_rule=False)
    return remove_all_diacritics(noun) if count_syllables(noun, true_syllabification=False) == 1 else noun


def capitalize_basic_forms(noun_temp: dict) -> dict:
    for key in noun_temp:
        if key not in [GENDERS, "aklito"]:
            noun_temp[key] = ','.join([f.capitalize() for f in noun_temp[key].split(',')])
    return noun_temp

