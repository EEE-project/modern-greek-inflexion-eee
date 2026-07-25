from ._version import __version__
__author__ = "Krzysztof Hilman (krzysztof.hilman@gmail.com), Oleg Sadov (oleg.sadov@gmail.com)"

__copyright__ = "Copyright (c) 2014-2024 Krzysztof Hilman, 2026 Oleg Sadov"
# Use of this source code is governed by the MIT license.
__license__ = "MIT"

from .adjective import Adjective
from .adverb import Adverb
from .article import Article
from .noun import Noun
from .pronoun import Pronoun
from .numeral import Numeral
from .verb import Verb
from .resources.pronouns import (
    PRONOUN_LEMMAS, PRONOUN_LEMMAS_GENDERED, PRONOUN_LEMMAS_PERSONAL,
    PRONOUN_LEMMAS_INDECLINABLE,
)
from .resources.numerals import quant_adj, quant_noun

