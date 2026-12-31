from unittest import TestCase

from modern_greek_inflexion_eee import Noun
from modern_greek_accentuation_eee.accentuation import count_syllables, remove_all_diacritics, where_is_accent
from modern_greek_inflexion_eee.resources.variables import MASC, NEUT, FEM, FEM_SG, NEUT_SG, NEUT_PL, MASC_FEM, \
    MASC_PL, FEM_PL


def _paradigm(gender, singular, plural):
    """Noun().all() for one gender from the nom, gen, acc and voc of each number; a comma separates two forms."""
    return {gender: {number: {case: set(form.split(',')) for case, form in zip(('nom', 'gen', 'acc', 'voc'), forms)}
                     for number, forms in (('sg', singular), ('pl', plural))}}


def _all_forms(paradigm):
    """Every form of every cell of a Noun().all() result, the empty ones too."""
    return {form for numbers in paradigm.values() for cases in numbers.values() for forms in cases.values() for form in forms}


class NounTests(TestCase):

    def test_noun_kalos(self):
        self.assertDictEqual(
            Noun('κάλως', gender=MASC).all(),
            {'masc': {'sg': {'nom': {'κάλως'},
                             'acc': {'κάλων'},
                             'gen': {'κάλω'}, 'voc': {'κάλως'}},
                      'pl': {'nom': {'κάλω'}, 'acc': {'κάλως'}, 'voc': {'κάλω'}, 'gen': {'κάλων'}}}},
        )

    def test_noun_gynaika(self):
        """should return dictionary with all possible cases"""
        self.assertDictEqual(
            Noun('γυναίκα').all(),
            {'fem': {'sg': {'nom': {'γυναίκα'}, 'gen': {'γυναίκας'}, 'voc': {'γυναίκα'}, 'acc': {'γυναίκα'}},
                     'pl': {'nom': {'γυναίκες'}, 'gen': {'γυναικών'}, 'voc': {'γυναίκες'}, 'acc': {'γυναίκες'}}}},
        )

    def test_noun_noima(self):
        # noun+'ων' ('νοήμων') collides with an unrelated real adjective --
        # must not be misdetected as pluralia tantum.
        self.assertDictEqual(
            Noun('νόημα').all(),
            {'neut': {'sg': {'nom': {'νόημα'}, 'gen': {'νοήματος'}, 'voc': {'νόημα'}, 'acc': {'νόημα'}},
                      'pl': {'nom': {'νοήματα'}, 'gen': {'νοημάτων'}, 'voc': {'νοήματα'}, 'acc': {'νοήματα'}}}},
        )

    def test_noun_pneuma(self):
        # noun+'ων' ('πνεύμων') collides with the unrelated word for "lung".
        self.assertDictEqual(
            Noun('πνεύμα').all(),
            {'neut': {'sg': {'nom': {'πνεύμα'}, 'gen': {'πνεύματος'}, 'voc': {'πνεύμα'}, 'acc': {'πνεύμα'}},
                      'pl': {'nom': {'πνεύματα'}, 'gen': {'πνευμάτων'}, 'voc': {'πνεύματα'}, 'acc': {'πνεύματα'}}}},
        )

    def test_noun_aima(self):
        # noun+'ων' ('αίμων') collides with the proper name Αίμων (Haemon).
        self.assertDictEqual(
            Noun('αίμα').all(),
            {'neut': {'sg': {'nom': {'αίμα'}, 'gen': {'αίματος'}, 'voc': {'αίμα'}, 'acc': {'αίμα'}},
                      'pl': {'nom': {'αίματα'}, 'gen': {'αιμάτων'}, 'voc': {'αίματα'}, 'acc': {'αίματα'}}}},
        )

    def test_noun_deka(self):
        self.assertDictEqual(
            Noun('δέκα', gender=NEUT, aklito='aklito').all(),
            {'neut': {'pl': {'nom': {'δέκα'}, 'voc': {'δέκα'}, 'gen': {'δέκα'}, 'acc': {'δέκα'}},
                      'sg': {'nom': {'δέκα'}, 'voc': {'δέκα'}, 'gen': {'δέκα'}, 'acc': {'δέκα'}}}}

        )

    def test_noun_rhgas(self):
        self.assertDictEqual(
            Noun('ρήγας', gender=MASC).all(),
            {'masc':
                 {'sg': {'nom': {'ρήγας'}, 'gen': {'ρήγα'}, 'voc': {'ρήγα'}, 'acc': {'ρήγα'}},
                  'pl': {'nom': {'ρηγάδες'}, 'gen': {'ρηγάδων'}, 'voc': {'ρηγάδες'}, 'acc': {'ρηγάδες'}}}})

    def test_noun_mpousi(self):
        self.assertDictEqual(
            Noun('μπούσι').all(),
            {'neut': {'pl': {'voc': {'μπούσια'}, 'acc': {'μπούσια'}, 'gen': {''}, 'nom': {'μπούσια'}},
                      'sg': {'voc': {'μπούσι'}, 'acc': {'μπούσι'}, 'gen': {''}, 'nom': {'μπούσι'}}}}
        )

    def test_noun_tha(self):
        self.assertDictEqual(
            Noun('θα', gender=NEUT_PL, aklito=True).all(),
            {'neut': {'sg': {'gen': {''}, 'acc': {''}, 'nom': {''}, 'voc': {''}},
                      'pl': {'acc': {'θα'}, 'gen': {'θα'}, 'nom': {'θα'}, 'voc': {'θα'}}}}

        )

    def test_noun_gialakias(self):
        self.assertDictEqual(
            Noun('γυαλάκιας').all(),
            {'masc': {
                'pl': {'nom': {'γυαλάκηδες'}, 'acc': {'γυαλάκηδες'}, 'voc': {'γυαλάκηδες'}, 'gen': {'γυαλάκηδων'}},
                'sg': {'nom': {'γυαλάκιας'}, 'voc': {'γυαλάκια'}, 'gen': {'γυαλάκια'}, 'acc': {'γυαλάκια'}}}},

        )

    def test_noun_kanagias(self):
        self.assertDictEqual(
            Noun('κανάγιας').all(),
            {'masc': {'pl': {'acc': {'κανάγηδες', 'κανάγιες'},
                             'gen': {'καναγίων', 'κανάγηδων'},
                             'nom': {'κανάγηδες', 'κανάγιες'},
                             'voc': {'κανάγηδες', 'κανάγιες'}},
                      'sg': {'acc': {'κανάγια'},
                             'gen': {'κανάγια'},
                             'nom': {'κανάγιας'},
                             'voc': {'κανάγια'}}}},

        )

    def test_noun_antipapas(self):
        self.assertDictEqual(
            Noun('αντίπαπας').all(),
            {'masc': {'pl': {'acc': {'αντιπαπάδες'},
                             'gen': {'αντιπαπάδων'},
                             'nom': {'αντιπαπάδες'},
                             'voc': {'αντιπαπάδες'}},
                      'sg': {'acc': {'αντίπαπα'},
                             'gen': {'αντίπαπα'},
                             'nom': {'αντίπαπας'},
                             'voc': {'αντίπαπα'}}}}
        )

    def test_noun_serbika(self):
        self.assertDictEqual(
            Noun('σερβικά').all(),
            {'neut': {'pl': {'acc': {'σερβικά'},
                             'gen': {'σερβικών'},
                             'nom': {'σερβικά'},
                             'voc': {'σερβικά'}},
                      'sg': {'acc': {''}, 'gen': {''}, 'nom': {''}, 'voc': {''}}}},
        )

    def test_noun_pais(self):
        self.assertDictEqual(
            Noun('παις', gender=MASC).all(),
            {'masc': {'pl': {'acc': {'παίδες'},
                             'gen': {'παίδων'},
                             'nom': {'παίδες'},
                             'voc': {'παίδες'}},
                      'sg': {'acc': {'παίδα'},
                             'gen': {'παιδός'},
                             'nom': {'παις'},
                             'voc': {'παι'}}}},

        )

    def test_noun_egkuos(self):
        self.assertDictEqual(
            Noun('έγκυος', gender=FEM).all(),
            {'fem': {'pl': {'acc': {'εγκύους', 'έγκυους'},
                            'gen': {'εγκύων', 'έγκυων'},
                            'nom': {'έγκυοι'},
                            'voc': {'έγκυοι'}},
                     'sg': {'acc': {'έγκυο'},
                            'gen': {'εγκύου'},
                            'nom': {'έγκυος'},
                            'voc': {'έγκυε'}}}}

        )

    def test_noun_sus(self):
        self.assertDictEqual(
            Noun('συς').all(),
            {'fem': {'pl': {'gen': {'συών'}, 'nom': {'σύες'}, 'voc': {'σύες'}, 'acc': {'σύες'}},
                     'sg': {'gen': {'συός'}, 'nom': {'συς'}, 'voc': {'συ'}, 'acc': {'συ', 'συν'}}},
             'masc': {'pl': {'gen': {'συών'}, 'nom': {'σύες'}, 'voc': {'σύες'}, 'acc': {'σύες'}},
                      'sg': {'gen': {'συός'}, 'nom': {'συς'}, 'voc': {'συ'}, 'acc': {'συ', 'συν'}}}}

        )

    def test_noun_limenarxhs(self):

        self.assertDictEqual(
            Noun('λιμενάρχης', gender=MASC_FEM).all(),
            {'fem': {'pl': {'acc': {'λιμενάρχες'},
                            'gen': {'λιμεναρχών'},
                            'nom': {'λιμενάρχες'},
                            'voc': {'λιμενάρχες'}},
                     'sg': {'acc': {'λιμενάρχη'},
                            'gen': {'λιμενάρχου'},
                            'nom': {'λιμενάρχης'},
                            'voc': {'λιμενάρχα'}}},
             'masc': {'pl': {'acc': {'λιμενάρχες'},
                             'gen': {'λιμεναρχών'},
                             'nom': {'λιμενάρχες'},
                             'voc': {'λιμενάρχες'}},
                      'sg': {'acc': {'λιμενάρχη'},
                             'gen': {'λιμενάρχου', 'λιμενάρχη'},
                             'nom': {'λιμενάρχης'},
                             'voc': {'λιμενάρχα'}}}},
        )

    def test_noun_diafwnwn(self):
        self.assertDictEqual(
            Noun('διαφωνών').all(),
            {'masc': {'pl': {'acc': {'διαφωνούντες'},
                             'gen': {'διαφωνούντων'},
                             'nom': {'διαφωνούντες'},
                             'voc': {'διαφωνούντες'}},
                      'sg': {'acc': {'διαφωνούντα'},
                             'gen': {'διαφωνούντος'},
                             'nom': {'διαφωνών'},
                             'voc': {'διαφωνών'}}}}
        )

    def test_noun_kidemonas(self):
        self.assertDictEqual(
            Noun('κηδεμόνας', gender=MASC_FEM).all(),
            {'fem': {'pl': {'acc': {'κηδεμόνες'},
                            'gen': {'κηδεμόνων'},
                            'nom': {'κηδεμόνες'},
                            'voc': {'κηδεμόνες'}},
                     'sg': {'acc': {'κηδεμόνα'},
                            'gen': {'κηδεμόνος'},
                            'nom': {'κηδεμόνας'},
                            'voc': {'κηδεμόνα'}}},
             'masc': {'pl': {'acc': {'κηδεμόνες'},
                             'gen': {'κηδεμόνων'},
                             'nom': {'κηδεμόνες'},
                             'voc': {'κηδεμόνες'}},
                      'sg': {'acc': {'κηδεμόνα'},
                             'gen': {'κηδεμόνα', 'κηδεμόνος'},
                             'nom': {'κηδεμόνας'},
                             'voc': {'κηδεμόνα'}}}},
        )

    def test_noun_ris(self):
        # Smyth 259: ὦ ῥίς
        self.assertDictEqual(
            Noun('ρις').all(),
            {'fem': {'pl': {'acc': {'ρίνες'},
                            'gen': {'ρινών'},
                            'nom': {'ρίνες'},
                            'voc': {'ρίνες'}},
                     'sg': {'acc': {'ρίνα'},
                            'gen': {'ρινός'},
                            'nom': {'ρις'},
                            'voc': {'ρις'}}}}

        )

    def test_noun_orash(self):
        self.assertDictEqual(
            Noun('όραση').all(),
            {'fem': {'pl': {'acc': {'οράσεις'},
                            'gen': {'οράσεων'},
                            'nom': {'οράσεις'},
                            'voc': {'οράσεις'}},
                     'sg': {'acc': {'όραση'},
                            'gen': {'οράσεως', 'όρασης'},
                            'nom': {'όρασις', 'όραση'},
                            'voc': {'όραση'}}}}

        )

    def test_noun_polh(self):
        self.assertDictEqual(
            Noun('πόλη').all(),
            {'fem': {'pl': {'acc': {'πόλεις'},
                            'gen': {'πόλεων'},
                            'nom': {'πόλεις'},
                            'voc': {'πόλεις'}},
                     'sg': {'acc': {'πόλη', 'πόλιν'},
                            'gen': {'πόλεως', 'πόλης'},
                            'nom': {'πόλη', 'πόλις'},
                            'voc': {'πόλη'}}}}

        )

    def test_noun_magio(self):
        self.assertDictEqual(
            Noun('μαγιό', gender=NEUT, aklito=True).all(),
            {'neut': {'pl': {'acc': {'μαγιό'},
                             'gen': {'μαγιό'},
                             'nom': {'μαγιό'},
                             'voc': {'μαγιό'}},
                      'sg': {'acc': {'μαγιό'},
                             'gen': {'μαγιό'},
                             'nom': {'μαγιό'},
                             'voc': {'μαγιό'}}}}

        )

    def test_noun_anthos(self):
        self.assertDictEqual(
            Noun('άνθος').all(),
            {'neut': {'pl': {'acc': {'άνθη'},
                             'gen': {'ανθέων'},
                             'nom': {'άνθη'},
                             'voc': {'άνθη'}},
                      'sg': {'acc': {'άνθος'},
                             'gen': {'άνθους'},
                             'nom': {'άνθος'},
                             'voc': {'άνθος'}}}}

        )

    def test_noun_agxos(self):
        self.assertDictEqual(
            Noun('άγχος').all(),
            {'neut': {'pl': {'acc': {'άγχη'}, 'nom': {'άγχη'}, 'voc': {'άγχη'}},
                      'sg': {'acc': {'άγχος'},
                             'gen': {'άγχους'},
                             'nom': {'άγχος'},
                             'voc': {'άγχος'}}}}

        )

    def test_noun_embadon(self):
        self.assertDictEqual(
            Noun('εμβαδόν').all(),
            {'neut': {'pl': {'acc': {'εμβαδά'},
                             'gen': {'εμβαδών'},
                             'nom': {'εμβαδά'},
                             'voc': {'εμβαδά'}},
                      'sg': {'acc': {'εμβαδόν'},
                             'gen': {'εμβαδού'},
                             'nom': {'εμβαδόν'},
                             'voc': {'εμβαδόν'}}}}

        )

    def test_noun_mili(self):
        self.assertDictEqual(
            Noun('μίλι').all(),
            {'neut': {'pl': {'acc': {'μίλια'},
                             'gen': {'μιλίων'},
                             'nom': {'μίλια'},
                             'voc': {'μίλια'}},
                      'sg': {'acc': {'μίλι'},
                             'gen': {'μιλίου'},
                             'nom': {'μίλι'},
                             'voc': {'μίλι'}}}}

        )

    def test_noun_alas(self):
        self.assertDictEqual(
            Noun('άλας', gender=NEUT).all(),
            {'neut': {'pl': {'acc': {'άλατα'},
                             'gen': {'αλάτων'},
                             'nom': {'άλατα'},
                             'voc': {'άλατα'}},
                      'sg': {'acc': {'άλας'},
                             'gen': {'άλατος'},
                             'nom': {'άλας'},
                             'voc': {'άλας'}}}}

        )

    def test_noun_xaris(self):
        self.assertDictEqual(
            Noun('χάρις').all(),
            {'fem': {'pl': {'acc': {'χάριτες'},
                            'gen': {'χαρίτων'},
                            'nom': {'χάριτες'},
                            'voc': {'χάριτες'}},
                     'sg': {'acc': {'χάριν'},
                            'gen': {'χάριτος'},
                            'nom': {'χάρις'},
                            'voc': {'χάρι'}}}}

        )

    def test_noun_kathgoroumenh(self):
        self.assertDictEqual(
            Noun('κατηγορουμένη').all(),
            {'fem': {'pl': {'acc': {'κατηγορούμενες'},
                            'gen': {'κατηγορουμένων'},
                            'nom': {'κατηγορούμενες'},
                            'voc': {'κατηγορούμενες'}},
                     'sg': {'acc': {'κατηγορουμένη'},
                            'gen': {'κατηγορουμένης'},
                            'nom': {'κατηγορουμένη'},
                            'voc': {'κατηγορουμένη'}}}}

        )

    def test_noun_erwmenh(self):
        self.assertDictEqual(
            Noun('ερωμένη').all(),
            {'fem': {'pl': {'acc': {'ερωμένες'},
                            'gen': {'ερωμένων'},
                            'nom': {'ερωμένες'},
                            'voc': {'ερωμένες'}},
                     'sg': {'acc': {'ερωμένη'},
                            'gen': {'ερωμένης'},
                            'nom': {'ερωμένη'},
                            'voc': {'ερωμένη'}}}}

        )

    def test_noun_upnakos(self):
        self.assertDictEqual(
            Noun('υπνάκος').all(),
            {'masc': {'pl': {'acc': {'υπνάκους'},
                             'gen': {'υπνάκων'},
                             'nom': {'υπνάκοι'},
                             'voc': {'υπνάκοι'}},
                      'sg': {'acc': {'υπνάκο'},
                             'gen': {'υπνάκου'},
                             'nom': {'υπνάκος'},
                             'voc': {'υπνάκο', 'υπνάκε'}}}}

        )

    def test_noun_nufi(self):
        self.assertDictEqual(
            Noun('νύφη').all(),
            {'fem': {'pl': {'acc': {'νυφάδες', 'νύφες'},
                            'gen': {'νυφάδων'},
                            'nom': {'νυφάδες', 'νύφες'},
                            'voc': {'νυφάδες', 'νύφες'}},
                     'sg': {'acc': {'νύφη'},
                            'gen': {'νύφης'},
                            'nom': {'νύφη'},
                            'voc': {'νύφη'}}}}

        )

    def test_noun_barymangas(self):
        self.assertDictEqual(
            Noun('βαρύμαγκας').all(),
            {'masc': {'pl': {'acc': {'βαρύμαγκες'},
                             'gen': {'βαρύμαγκων'},
                             'nom': {'βαρύμαγκες'},
                             'voc': {'βαρύμαγκες'}},
                      'sg': {'acc': {'βαρύμαγκα'},
                             'gen': {'βαρύμαγκα'},
                             'nom': {'βαρύμαγκας'},
                             'voc': {'βαρύμαγκα'}}}}

        )

    def test_noun_amforeas(self):
        self.assertDictEqual(
            Noun('αμφορέας').all(),
            {'masc': {'pl': {'acc': {'αμφορείς'},
                             'gen': {'αμφορέων'},
                             'nom': {'αμφορείς'},
                             'voc': {'αμφορείς'}},
                      'sg': {'acc': {'αμφορέα'},
                             'gen': {'αμφορέως', 'αμφορέα'},
                             'nom': {'αμφορέας'},
                             'voc': {'αμφορέα'}}}}

        )

    def test_noun_pestrofa(self):
        self.assertDictEqual(
            Noun('πέστροφα').all(),
            {'fem': {'pl': {'acc': {'πέστροφες'},
                            'gen': {''},
                            'nom': {'πέστροφες'},
                            'voc': {'πέστροφες'}},
                     'sg': {'acc': {'πέστροφα'},
                            'gen': {'πέστροφας'},
                            'nom': {'πέστροφα'},
                            'voc': {'πέστροφα'}}}}

        )

    def test_noun_arthridida(self):
        self.assertDictEqual(
            Noun('αρθρίτιδα').all(),
            {'fem': {'pl': {'acc': {'αρθρίτιδες'},
                            'gen': {'αρθρίτιδων'},
                            'nom': {'αρθρίτιδες'},
                            'voc': {'αρθρίτιδες'}},
                     'sg': {'acc': {'αρθρίτιδα'},
                            'gen': {'αρθρίτιδας'},
                            'nom': {'αρθρίτιδα'},
                            'voc': {'αρθρίτιδα'}}}}

        )

    def test_noun_mama(self):
        self.assertDictEqual(
            Noun('μαμά').all(),
            {'fem': {'pl': {'acc': {'μαμάδες'},
                            'gen': {'μαμάδων'},
                            'nom': {'μαμάδες'},
                            'voc': {'μαμάδες'}},
                     'sg': {'acc': {'μαμά'},
                            'gen': {'μαμάς'},
                            'nom': {'μαμά'},
                            'voc': {'μαμά'}}}}

        )

    def test_noun_sofia(self):
        self.assertDictEqual(
            Noun('σοφία').all(),
            {'fem': {'pl': {'acc': {'σοφίες'},
                            'gen': {'σοφιών'},
                            'nom': {'σοφίες'},
                            'voc': {'σοφίες'}},
                     'sg': {'acc': {'σοφία'},
                            'gen': {'σοφίας'},
                            'nom': {'σοφία'},
                            'voc': {'σοφία'}}}}

        )

    def test_noun_giagia(self):
        self.assertDictEqual(
            Noun('γιαγιά').all(),
            {'fem': {'pl': {'acc': {'γιαγιάδες', 'γιαγιές'},
                            'gen': {'γιαγιάδων'},
                            'nom': {'γιαγιάδες', 'γιαγιές'},
                            'voc': {'γιαγιάδες', 'γιαγιές'}},
                     'sg': {'acc': {'γιαγιά'},
                            'gen': {'γιαγιάς'},
                            'nom': {'γιαγιά'},
                            'voc': {'γιαγιά'}}}},
        )

    def test_noun_peina(self):
        self.assertDictEqual(
            Noun('πείνα').all(),
            {'fem': {'pl': {'acc': {'πείνες'},
                            'gen': {''},
                            'nom': {'πείνες'},
                            'voc': {'πείνες'}},
                     'sg': {'acc': {'πείνα'},
                            'gen': {'πείνας'},
                            'nom': {'πείνα'},
                            'voc': {'πείνα'}}}}

        )


    def test_noun_anthropas(self):
        # laika should not get a gen on os
        self.assertDictEqual(
            Noun("άνθρωπας", gender=MASC).all(),
            {'masc': {'pl': {'acc': {'άνθρωπες'},
                             'gen': {'ανθρώπων'},
                             'nom': {'άνθρωπες'},
                             'voc': {'άνθρωπες'}},
                      'sg': {'acc': {'άνθρωπα'},
                             'gen': {'άνθρωπα'},
                             'nom': {'άνθρωπας'},
                             'voc': {'άνθρωπα'}}}}

        )


    def test_noun_upezwkws(self):
        self.assertDictEqual(
            Noun('υπεζωκώς', gender=MASC).all(),
            {'masc': {'pl': {'acc': {'υπεζωκότες'},
                             'gen': {'υπεζωκότων'},
                             'nom': {'υπεζωκότες'},
                             'voc': {'υπεζωκότες'}},
                      'sg': {'acc': {'υπεζωκότα'},
                             'gen': {'υπεζωκότος'},
                             'nom': {'υπεζωκώς'},
                             'voc': {'υπεζωκώς'}}}},
        )

    def test_noun_therapeuon(self):
        self.assertDictEqual(
            Noun('θεράπων').all(),
            {'masc': {'pl': {'acc': {'θεράποντες'},
                             'gen': {'θεραπόντων'},
                             'nom': {'θεράποντες'},
                             'voc': {'θεράποντες'}},
                      'sg': {'acc': {'θεράποντα'},
                             'gen': {'θεράποντος'},
                             'nom': {'θεράπων'},
                             'voc': {'θεράπων'}}}}

        )

    def test_noun_propappous(self):
        self.assertDictEqual(
            Noun('προπάππους').all(),
            {'masc': {'pl': {'acc': {'προπαππούδες'},
                             'gen': {'προπαππούδων'},
                             'nom': {'προπαππούδες'},
                             'voc': {'προπαππούδες'}},
                      'sg': {'acc': {'προπάππου'},
                             'gen': {'προπάππου'},
                             'nom': {'προπάππους'},
                             'voc': {'προπάππου'}}}}

        )

    def test_noun_apoplous(self):
        self.assertDictEqual(
            Noun('απόπλους').all(),
            {'masc': {'pl': {'acc': {'απόπλους'},
                             'gen': {'απόπλων'},
                             'nom': {'απόπλοι'},
                             'voc': {'απόπλοι'}},
                      'sg': {'acc': {'απόπλου'},
                             'gen': {'απόπλου'},
                             'nom': {'απόπλους'},
                             'voc': {'απόπλου'}}}}

        )

    def test_noun_ripsaspis(self):
        self.assertDictEqual(
            Noun('ρίψασπις', gender=MASC).all(),
            {'masc': {'pl': {'acc': {'ριψάσπιδες'},
                             'gen': {'ριψασπίδων'},
                             'nom': {'ριψάσπιδες'},
                             'voc': {'ριψάσπιδες'}},
                      'sg': {'acc': {'ριψάσπιδα'},
                             'gen': {'ριψάσπιδος'},
                             'nom': {'ρίψασπις'},
                             'voc': {'ρίψασπι'}}}}

        )

    def test_noun_kapetanios(self):
        self.assertDictEqual(
            Noun('καπετάνιος').all(),
            {'masc': {'pl': {'acc': {'καπετάνιους', 'καπεταναίους'},
                             'gen': {'καπεταναίων', 'καπετάνιων'},
                             'nom': {'καπετάνιοι', 'καπεταναίοι'},
                             'voc': {'καπετάνιοι', 'καπεταναίοι'}},
                      'sg': {'acc': {'καπετάνιο'},
                             'gen': {'καπετάνιου'},
                             'nom': {'καπετάνιος'},
                             'voc': {'καπετάνιο', 'καπετάνιε'}}}},
        )

    def test_noun_mpouloukpashs(self):
        self.assertDictEqual(
            Noun('μπουλούκμπασης').all(),
            {'masc': {'pl': {'acc': {'μπουλουκμπασήδες'},
                             'gen': {'μπουλουκμπασήδων'},
                             'nom': {'μπουλουκμπασήδες'},
                             'voc': {'μπουλουκμπασήδες'}},
                      'sg': {'acc': {'μπουλούκμπαση'},
                             'gen': {'μπουλούκμπαση'},
                             'nom': {'μπουλούκμπασης'},
                             'voc': {'μπουλούκμπαση'}}}}

        )

    def test_noun_prutanhs(self):
        self.assertDictEqual(
            Noun('πρύτανης', gender=MASC_FEM).all(),
            {'fem': {'pl': {'acc': {'πρυτάνεις'},
                            'gen': {'πρυτάνεων'},
                            'nom': {'πρυτάνεις'},
                            'voc': {'πρυτάνεις'}},
                     'sg': {'acc': {'πρύτανη'},
                            'gen': {'πρυτάνεως'},
                            'nom': {'πρύτανης'},
                            'voc': {'πρύτανη'}}},
             'masc': {'pl': {'acc': {'πρυτάνεις'},
                             'gen': {'πρυτάνεων'},
                             'nom': {'πρυτάνεις'},
                             'voc': {'πρυτάνεις'}},
                      'sg': {'acc': {'πρύτανη'},
                             'gen': {'πρυτάνεως', 'πρύτανη'},
                             'nom': {'πρύτανης'},
                             'voc': {'πρύτανη'}}}},

        )

    def test_noun_tsapanhs(self):
        self.assertDictEqual(
            Noun('τσοπάνης').all(),
            {'masc': {'pl': {'acc': {'τσοπάνηδες', 'τσοπαναραίους'},
                             'gen': {'τσοπάνηδων', 'τσοπαναραίων'},
                             'nom': {'τσοπάνηδες', 'τσοπαναραίοι'},
                             'voc': {'τσοπάνηδες', 'τσοπαναραίοι'}},
                      'sg': {'acc': {'τσοπάνη'},
                             'gen': {'τσοπάνη'},
                             'nom': {'τσοπάνης'},
                             'voc': {'τσοπάνη'}}}}

        )

    def test_noun_noikokurhs(self):
        self.assertDictEqual(
            Noun('νοικοκύρης').all(),
            {'masc': {'pl': {'acc': {'νοικοκύρηδες', 'νοικοκυραίους'},
                             'gen': {'νοικοκυραίων', 'νοικοκύρηδων'},
                             'nom': {'νοικοκυραίοι', 'νοικοκύρηδες'},
                             'voc': {'νοικοκυραίοι', 'νοικοκύρηδες'}},
                      'sg': {'acc': {'νοικοκύρη'},
                             'gen': {'νοικοκύρη'},
                             'nom': {'νοικοκύρης'},
                             'voc': {'νοικοκύρη'}}}}

        )

    def test_noun_laxeiopolis(self):
        self.assertDictEqual(
            Noun('λαχειοπώλης').all(),
            {'masc': {'pl': {'acc': {'λαχειοπώλες', 'λαχειοπώληδες'},
                             'gen': {'λαχειοπώληδων', 'λαχειοπωλών'},
                             'nom': {'λαχειοπώλες', 'λαχειοπώληδες'},
                             'voc': {'λαχειοπώλες', 'λαχειοπώληδες'}},
                      'sg': {'acc': {'λαχειοπώλη'},
                             'gen': {'λαχειοπώλη'},
                             'nom': {'λαχειοπώλης'},
                             'voc': {'λαχειοπώλη'}}}}

        )

    def test_noun_xorofulakas(self):
        self.assertDictEqual(
            Noun('χωροφύλακας').all(),
            {'masc': {'pl': {'acc': {'χωροφυλάκους', 'χωροφύλακες'},
                             'gen': {'χωροφυλάκων'},
                             'nom': {'χωροφυλάκοι', 'χωροφύλακες'},
                             'voc': {'χωροφυλάκοι', 'χωροφύλακες'}},
                      'sg': {'acc': {'χωροφύλακα'},
                             'gen': {'χωροφύλακα'},
                             'nom': {'χωροφύλακας'},
                             'voc': {'χωροφύλακα'}}}}

        )

    def test_noun_pateras(self):
        self.assertDictEqual(
            Noun('πατέρας').all(),
            {'masc': {'pl': {'acc': {'πατέρες', 'πατεράδες'},
                             'gen': {'πατεράδων', 'πατέρων'},
                             'nom': {'πατέρες', 'πατεράδες'},
                             'voc': {'πατέρες', 'πατεράδες'}},
                      'sg': {'acc': {'πατέρα'},
                             'gen': {'πατέρα', 'πατρός'},
                             'nom': {'πατέρας'},
                             'voc': {'πατέρα', 'πάτερ'}}}}

        )

    def test_noun_aeras(self):
        self.assertDictEqual(
            Noun('αέρας').all(),
            {'masc': {'pl': {'acc': {'αέρηδες', 'αέρες'},
                             'gen': {'αέρων', 'αέρηδων'},
                             'nom': {'αέρηδες', 'αέρες'},
                             'voc': {'αέρηδες', 'αέρες'}},
                      'sg': {'acc': {'αέρα'},
                             'gen': {'αέρα', 'αέρος'},
                             'nom': {'αέρας'},
                             'voc': {'αέρα'}}}}

        )

    def test_noun_thyronoiksia(self):
        """with pluralia tantum you have to say it explicitly"""
        self.assertDictEqual(
            Noun('θυρανοίξια', gender=NEUT_PL).all(),
            {'neut': {
                'pl': {'voc': {'θυρανοίξια'}, 'acc': {'θυρανοίξια'}, 'gen': {'θυρανοιξιών'}, 'nom': {'θυρανοίξια'}},
                'sg': {'voc': {''}, 'acc': {''}, 'gen': {''}, 'nom': {''}}}}
        )

    def test_noun_kanones_masc_pl(self):
        """REGRESSION: masc -ας/-ες pluralia tantum given by plural form
        must NOT have its genitive plural stress forced to the ultimate --
        'kanones' -> gen 'kanonon' (fixed stress, matching the properly
        lemma-derived Noun('kanonas').all()), not the 'kanonwn' this used
        to produce by blindly forcing ultimate for every -es ending
        (confirmed against Wiktionary 2026-08-19)."""
        self.assertDictEqual(
            Noun('κανόνες', gender=MASC_PL).all(),
            {'masc': {
                'pl': {'voc': {'κανόνες'}, 'acc': {'κανόνες'}, 'gen': {'κανόνων'}, 'nom': {'κανόνες'}},
                'sg': {'voc': {''}, 'acc': {''}, 'gen': {''}, 'nom': {''}}}}
        )

    def test_noun_pateres_masc_pl(self):
        """Same fix, second masc -ας/-ες word (patera/patres/pateron), to
        confirm the first case wasn't a one-off coincidence."""
        self.assertDictEqual(
            Noun('πατέρες', gender=MASC_PL).all(),
            {'masc': {
                'pl': {'voc': {'πατέρες'}, 'acc': {'πατέρες'}, 'gen': {'πατέρων'}, 'nom': {'πατέρες'}},
                'sg': {'voc': {''}, 'acc': {''}, 'gen': {''}, 'nom': {''}}}}
        )

    def test_noun_ores_fem_pl_still_shifts_to_ultimate(self):
        """Fem -α/-ες pluralia tantum keeps shifting genitive plural stress
        to the ultimate (ώρα/ώρες -> ωρών) -- unaffected by the masc fix
        above, since that only narrows when ultimate gets forced, and fem
        keeps forcing it every time."""
        self.assertDictEqual(
            Noun('ώρες', gender=FEM_PL).all(),
            {'fem': {
                'pl': {'voc': {'ώρες'}, 'acc': {'ώρες'}, 'gen': {'ωρών'}, 'nom': {'ώρες'}},
                'sg': {'voc': {''}, 'acc': {''}, 'gen': {''}, 'nom': {''}}}}
        )

    def test_noun_xaos(self):
        """-os neuter sg tantum"""
        self.assertDictEqual(
            Noun('χάος', gender=NEUT_SG).all(),
            {'neut': {
                'pl': {'acc': {''}, 'nom': {''}, 'voc': {''}},
                'sg': {'acc': {'χάος'}, 'gen': {'χάους'}, 'nom': {'χάος'}, 'voc': {'χάος'}}}
            }
        )

    def test_noun_olon(self):
        """-on neuter sg tantum"""
        self.assertDictEqual(
            Noun('όλον', gender=NEUT_SG).all(),
            {'neut':
                 {'pl':
                      {'acc': {''}, 'nom': {''}, 'voc': {''}},
                  'sg':
                      {'acc': {'όλον'}, 'gen': {'όλου'}, 'nom': {'όλον'}, 'voc': {'όλον'}}
                  }
             })

    def test_noun_paron(self):
        self.assertDictEqual(
            Noun('παρόν', gender=NEUT).all(),
            {'neut': {'pl': {'acc': {'παρόντα'},
                             'gen': {'παρόντων'},
                             'nom': {'παρόντα'},
                             'voc': {'παρόντα'}},
                      'sg': {'acc': {'παρόν'},
                             'gen': {'παρόντος'},
                             'nom': {'παρόν'},
                             'voc': {'παρόν'}}}},

        )

    def test_noun_alieus(self):
        self.assertDictEqual(Noun('αλιεύς').all(),
                             {'masc': {'pl': {'acc': {'αλιείς'},
                                              'gen': {'αλιέων'},
                                              'nom': {'αλιείς'},
                                              'voc': {'αλιείς'}},
                                       'sg': {'acc': {'αλιέα'},
                                              'gen': {'αλιέως'},
                                              'nom': {'αλιεύς'},
                                              'voc': {'αλιεύ'}}}}

                             )

    def test_noun_hmifws(self):
        """-ws neuter sg tantum"""
        self.assertDictEqual(
            Noun('ημίφως', gender=NEUT_SG).all(),
            {'neut':
                 {'pl':
                      {'acc': {''}, 'nom': {''}, 'voc': {''}},
                  'sg': {'acc': {'ημίφως'}, 'gen': {'ημίφωτος'}, 'nom': {'ημίφως'}, 'voc': {'ημίφως'}}}}
        )

    def test_noun_alytarchos(self):
        self.assertDictEqual(
            Noun('αλύταρχος', gender=MASC).all(),
            {'masc': {'sg': {'nom': {'αλύταρχος'}, 'acc': {'αλύταρχο'}, 'voc': {'αλύταρχε'}, 'gen': {'αλύταρχου'}},
                      'pl': {'nom': {'αλύταρχοι'}, 'acc': {'αλύταρχους'}, 'voc': {'αλύταρχοι'}, 'gen': {'αλύταρχων'}}}}
        )

    def test_noun_estiator(self):
        self.assertDictEqual(
            Noun('εστιάτωρ').all(),
            {'masc': {'sg': {'gen': {'εστιάτορος'}, 'acc': {'εστιάτορα'}, 'voc': {'εστιάτορ'}, 'nom': {'εστιάτωρ'}},
                      'pl': {'gen': {'εστιατόρων'}, 'acc': {'εστιάτορες'}, 'voc': {'εστιάτορες'},
                             'nom': {'εστιάτορες'}}}}
        )

    def test_noun_kontes(self):
        self.assertDictEqual(
            Noun('κόντες').all(),
            {'masc': {'pl': {'nom': {'κόντηδες'}, 'gen': {'κόντηδων'}, 'voc': {'κόντηδες'}, 'acc': {'κόντηδες'}},
                      'sg': {'nom': {'κόντες'}, 'gen': {'κόντε'}, 'voc': {'κόντε'}, 'acc': {'κόντε'}}}}
        )

    def test_noun_belhnekes(self):
        self.assertDictEqual(
            Noun('βεληνεκές').all(),
            {'neut': {'pl': {'gen': {'βεληνεκών'}, 'voc': {'βεληνεκή'}, 'acc': {'βεληνεκή'}, 'nom': {'βεληνεκή'}},
                      'sg': {'gen': {'βεληνεκούς'}, 'voc': {'βεληνεκές'}, 'acc': {'βεληνεκές'}, 'nom': {'βεληνεκές'}}}}
        )

    def test_noun_pappous(self):
        self.assertDictEqual(
            Noun('παππούς').all(),
            {'masc': {'pl': {'acc': {'παππούδες'},
                             'gen': {'παππούδων'},
                             'nom': {'παππούδες'},
                             'voc': {'παππούδες'}},
                      'sg': {'acc': {'παππού'},
                             'gen': {'παππού'},
                             'nom': {'παππούς'},
                             'voc': {'παππού'}}}}

        )

    def test_noun_asthenhs(self):
        self.assertDictEqual(
            Noun('ασθενής').all(),
            {'fem': {'pl': {'acc': {'ασθενείς'},
                            'gen': {'ασθενών'},
                            'nom': {'ασθενείς'},
                            'voc': {'ασθενείς'}},
                     'sg': {'acc': {'ασθενή'},
                            'gen': {'ασθενούς'},
                            'nom': {'ασθενής'},
                            'voc': {'ασθενή'}}},
             'masc': {'pl': {'acc': {'ασθενείς'},
                             'gen': {'ασθενών'},
                             'nom': {'ασθενείς'},
                             'voc': {'ασθενείς'}},
                      'sg': {'acc': {'ασθενή'},
                             'gen': {'ασθενούς', 'ασθενή'},
                             'nom': {'ασθενής'},
                             'voc': {'ασθενή'}}}}

        )

    def test_noun_afenths(self):
        self.assertDictEqual(
            Noun('αφέντης').all(),
            {'masc': {'pl': {'acc': {'αφεντάδες', 'αφέντες'},
                             'gen': {'αφεντών', 'αφεντάδων'},
                             'nom': {'αφεντάδες', 'αφέντες'},
                             'voc': {'αφεντάδες', 'αφέντες'}},
                      'sg': {'acc': {'αφέντη'},
                             'gen': {'αφέντη'},
                             'nom': {'αφέντης'},
                             'voc': {'αφέντη'}}}}

        )

    def test_noun_bhks(self):
        self.assertDictEqual(
            Noun('βηξ', gender=MASC).all(),
            {'masc': {'pl': {'acc': {'βήχες'},
                             'gen': {'βηχών'},
                             'nom': {'βήχες'},
                             'voc': {'βήχες'}},
                      'sg': {'acc': {'βήχα'},
                             'gen': {'βηχός'},
                             'nom': {'βηξ'},
                             'voc': {'βηξ'}}}}

        )

    def test_noun_gymnasiarxhs(self):
        self.assertDictEqual(
            Noun('γυμνασιάρχης', gender=MASC).all(),
            {'masc': {
                'sg': {'acc': {'γυμνασιάρχη'}, 'gen': {'γυμνασιάρχη'}, 'voc': {'γυμνασιάρχα'}, 'nom': {'γυμνασιάρχης'}},
                'pl': {'acc': {'γυμνασιάρχες'}, 'gen': {'γυμνασιαρχών'}, 'voc': {'γυμνασιάρχες'},
                       'nom': {'γυμνασιάρχες'}}}},
        )

    def test_noun_andras(self):
        self.assertDictEqual(
            Noun('άνδρας').all(),
            {'masc': {'pl': {'acc': {'άνδρες'}, 'gen': {'ανδρών'}, 'voc': {'άνδρες'}, 'nom': {'άνδρες'}},
                      'sg': {'nom': {'άνδρας'}, 'gen': {'άνδρα', 'ανδρός'}, 'acc': {'άνδρα'}, 'voc': {'άνδρα'}}}}
        )

    def test_noun_paidi(self):
        self.assertDictEqual(
            Noun('παιδί').all(),
            {'neut': {'sg': {'nom': {'παιδί'}, 'acc': {'παιδί'}, 'voc': {'παιδί'}, 'gen': {'παιδιού'}},
                      'pl': {'nom': {'παιδιά'}, 'acc': {'παιδιά'}, 'voc': {'παιδιά'}, 'gen': {'παιδιών'}}}},
        )

    def test_noun_dolario(self):
        self.assertDictEqual(
            Noun('δολάριο').all(),
            {'neut': {'pl': {'gen': {'δολαρίων'}, 'acc': {'δολάρια'}, 'nom': {'δολάρια'}, 'voc': {'δολάρια'}},
                      'sg': {'gen': {'δολαρίου'}, 'acc': {'δολάριο'}, 'nom': {'δολάριο'}, 'voc': {'δολάριο'}}}}
        )

    def test_noun_mathima(self):
        self.assertDictEqual(
            Noun('μάθημα').all(),
            {'neut': {'sg': {'gen': {'μαθήματος'}, 'acc': {'μάθημα'}, 'nom': {'μάθημα'}, 'voc': {'μάθημα'}},
                      'pl': {'gen': {'μαθημάτων'}, 'acc': {'μαθήματα'}, 'nom': {'μαθήματα'}, 'voc': {'μαθήματα'}}}}
        )

    def test_noun_yperthima(self):
        """
        sometimes there are no inflected form in our greek_corpus, in this situation gender info is required in order
        generate correct forms
        """
        self.assertDictEqual(
            Noun('υπέρθημα', gender=NEUT).all(),
            {'neut': {'sg': {'nom': {'υπέρθημα'}, 'gen': {'υπερθήματος'}, 'voc': {'υπέρθημα'}, 'acc': {'υπέρθημα'}},
                      'pl': {'nom': {'υπερθήματα'}, 'gen': {'υπερθημάτων'}, 'acc': {'υπερθήματα'},
                             'voc': {'υπερθήματα'}}}},
        )

    def test_noun_lathos(self):
        self.assertDictEqual(
            Noun('λάθος').all(),
            {'neut': {'sg': {'voc': {'λάθος'}, 'nom': {'λάθος'}, 'gen': {'λάθους'}, 'acc': {'λάθος'}},
                      'pl': {'voc': {'λάθη'}, 'nom': {'λάθη'}, 'gen': {'λαθών'}, 'acc': {'λάθη'}}}}

        )

    def test_noun_grammateas(self):
        self.assertDictEqual(
            Noun('γραμματέας', gender=MASC_FEM).all(),
            {'masc': {
                'pl': {'voc': {'γραμματείς'}, 'nom': {'γραμματείς'}, 'acc': {'γραμματείς'}, 'gen': {'γραμματέων'}},
                'sg': {'voc': {'γραμματέα'}, 'nom': {'γραμματέας'}, 'acc': {'γραμματέα'},
                       'gen': {'γραμματέα', 'γραμματέως'}}},
                'fem': {
                    'pl': {'voc': {'γραμματείς'}, 'nom': {'γραμματείς'}, 'acc': {'γραμματείς'}, 'gen': {'γραμματέων'}},
                    'sg': {'voc': {'γραμματέα'}, 'nom': {'γραμματέας'}, 'acc': {'γραμματέα'},
                           'gen': {'γραμματέως'}}}},
        )

    def test_noun_synenteuksi(self):
        self.assertDictEqual(
            Noun('συνέντευξη').all(),
            {'fem':
                 {'sg': {'nom': {'συνέντευξη', 'συνέντευξις'},
                         'gen': {'συνέντευξης', 'συνεντεύξεως'},
                         'voc': {'συνέντευξη'},
                         'acc': {'συνέντευξη'}},
                  'pl': {'nom': {'συνεντεύξεις'}, 'gen': {'συνεντεύξεων'}, 'voc': {'συνεντεύξεις'},
                         'acc': {'συνεντεύξεις'}}}}
        )

    def test_noun_xarh(self):
        self.assertDictEqual(
            Noun('χρήση').all(),
            {'fem': {'pl': {'nom': {'χρήσεις'}, 'acc': {'χρήσεις'}, 'gen': {'χρήσεων'}, 'voc': {'χρήσεις'}},
                     'sg': {'nom': {'χρήσις', 'χρήση'}, 'acc': {'χρήσιν', 'χρήση'}, 'gen': {'χρήσης', 'χρήσεως'}, 'voc': {'χρήση'}}}}

        )

    def test_noun_anthropos(self):
        self.assertDictEqual(
            Noun('άνθρωπος').all(),
            {'masc': {'sg': {'nom': {'άνθρωπος'}, 'gen': {'ανθρώπου'}, 'acc': {'άνθρωπο'}, 'voc': {'άνθρωπε'}},
                      'pl': {'nom': {'άνθρωποι'}, 'gen': {'ανθρώπων'}, 'acc': {'ανθρώπους'}, 'voc': {'άνθρωποι'}}}}
        )

    def test_noun_arxaiologos(self):
        self.assertDictEqual(
            Noun('αρχαιολόγος', gender=MASC_FEM).all(),
            {'fem': {
                'sg': {'acc': {'αρχαιολόγο'}, 'gen': {'αρχαιολόγου'}, 'voc': {'αρχαιολόγε'}, 'nom': {'αρχαιολόγος'}},
                'pl': {'acc': {'αρχαιολόγους'}, 'gen': {'αρχαιολόγων'}, 'voc': {'αρχαιολόγοι'},
                       'nom': {'αρχαιολόγοι'}}}, 'masc': {
                'sg': {'acc': {'αρχαιολόγο'}, 'gen': {'αρχαιολόγου'}, 'voc': {'αρχαιολόγε'}, 'nom': {'αρχαιολόγος'}},
                'pl': {'acc': {'αρχαιολόγους'}, 'gen': {'αρχαιολόγων'}, 'voc': {'αρχαιολόγοι'},
                       'nom': {'αρχαιολόγοι'}}}}
        )

    def test_noun_psifos(self):
        self.assertDictEqual(
            Noun('ψήφος').all(),
            {'fem': {'pl': {'acc': {'ψήφους'}, 'gen': {'ψήφων'}, 'voc': {'ψήφοι'}, 'nom': {'ψήφοι'}},
                     'sg': {'voc': {'ψήφε'}, 'gen': {'ψήφου'}, 'acc': {'ψήφο'}, 'nom': {'ψήφος'}}}}
        )

    def test_noun_nipiagogos(self):
        self.assertDictEqual(
            Noun('νηπιαγογός', gender=MASC_FEM).all(),
            {'fem': {'sg': {'acc': {'νηπιαγογό'}, 'nom': {'νηπιαγογός'}, 'voc': {'νηπιαγογέ'}, 'gen': {'νηπιαγογού'}},
                     'pl': {'acc': {'νηπιαγογούς'}, 'nom': {'νηπιαγογοί'}, 'voc': {'νηπιαγογοί'},
                            'gen': {'νηπιαγογών'}}},
             'masc': {'sg': {'acc': {'νηπιαγογό'}, 'nom': {'νηπιαγογός'}, 'voc': {'νηπιαγογέ'}, 'gen': {'νηπιαγογού'}},
                      'pl': {'acc': {'νηπιαγογούς'}, 'nom': {'νηπιαγογοί'}, 'voc': {'νηπιαγογοί'},
                             'gen': {'νηπιαγογών'}}}}
        )

    def test_noun_ipologistis(self):
        self.assertDictEqual(
            Noun('υπολογιστής').all(),
            {'masc': {
                'sg': {'voc': {'υπολογιστή'}, 'gen': {'υπολογιστή'}, 'acc': {'υπολογιστή'}, 'nom': {'υπολογιστής'}},
                'pl': {'voc': {'υπολογιστές'}, 'gen': {'υπολογιστών'}, 'acc': {'υπολογιστές'}, 'nom': {'υπολογιστές'}}}}
        )

    def test_noun_taksitzis(self):
        self.assertDictEqual(
            Noun('ταξιτζής').all(),
            {'masc': {
                'pl': {'gen': {'ταξιτζήδων'}, 'acc': {'ταξιτζήδες'}, 'nom': {'ταξιτζήδες'}, 'voc': {'ταξιτζήδες'}},
                'sg': {'gen': {'ταξιτζή'}, 'acc': {'ταξιτζή'}, 'nom': {'ταξιτζής'}, 'voc': {'ταξιτζή'}}}}
        )

    def test_noun_anaptiras(self):
        self.assertDictEqual(
            Noun('αναπτήρας').all(),
            {'masc': {'sg': {'acc': {'αναπτήρα'}, 'voc': {'αναπτήρα'}, 'nom': {'αναπτήρας'}, 'gen': {'αναπτήρα'}},
                      'pl': {'acc': {'αναπτήρες'}, 'voc': {'αναπτήρες'}, 'nom': {'αναπτήρες'}, 'gen': {'αναπτήρων'}}}}
        )

    def test_noun_euro(self):
        self.assertDictEqual(
            Noun('ευρώ', aklito=True).all(),
            {'neut': {'sg': {'voc': {'ευρώ'}, 'gen': {'ευρώ'}, 'acc': {'ευρώ'}, 'nom': {'ευρώ'}},
                      'pl': {'voc': {'ευρώ'}, 'gen': {'ευρώ'}, 'acc': {'ευρώ'}, 'nom': {'ευρώ'}}}}
        )

    def test_noun_filakas(self):
        self.assertDictEqual(
            Noun('φύλακας', gender=MASC_FEM).all(),
            {'fem': {'pl': {'acc': {'φύλακες'},
                            'gen': {'φυλάκων'},
                            'nom': {'φύλακες'},
                            'voc': {'φύλακες'}},
                     'sg': {'acc': {'φύλακα'},
                            'gen': {'φύλακος'},
                            'nom': {'φύλακας'},
                            'voc': {'φύλακα'}}},
             'masc': {'pl': {'acc': {'φύλακες'},
                             'gen': {'φυλάκων'},
                             'nom': {'φύλακες'},
                             'voc': {'φύλακες'}},
                      'sg': {'acc': {'φύλακα'},
                             'gen': {'φύλακος', 'φύλακα'},
                             'nom': {'φύλακας'},
                             'voc': {'φύλακα'}}}}

        )

    def test_noun_purosbesths(self):
        self.assertDictEqual(
            Noun('πυροσβεστής', gender=MASC_FEM).all(),
            {'fem': {'pl': {'acc': {'πυροσβεστές'},
                            'gen': {'πυροσβεστών'},
                            'nom': {'πυροσβεστές'},
                            'voc': {'πυροσβεστές'}},
                     'sg': {'acc': {'πυροσβεστή'},
                            'gen': {'πυροσβεστού'},
                            'nom': {'πυροσβεστής'},
                            'voc': {'πυροσβεστή'}}},
             'masc': {'pl': {'acc': {'πυροσβεστές'},
                             'gen': {'πυροσβεστών'},
                             'nom': {'πυροσβεστές'},
                             'voc': {'πυροσβεστές'}},
                      'sg': {'acc': {'πυροσβεστή'},
                             'gen': {'πυροσβεστή', 'πυροσβεστού'},
                             'nom': {'πυροσβεστής'},
                             'voc': {'πυροσβεστή'}}}}

        )

    def test_noun_kafes(self):
        self.assertDictEqual(
            Noun('καφές').all(),
            {'masc': {'sg': {'voc': {'καφέ'}, 'nom': {'καφές'}, 'gen': {'καφέ'}, 'acc': {'καφέ'}},
                      'pl': {'voc': {'καφέδες'}, 'nom': {'καφέδες'}, 'gen': {'καφέδων'}, 'acc': {'καφέδες'}}}}
        )

    def test_noun_dakru(self):
        self.assertDictEqual(
            Noun('δάκρυ').all(),
            {'neut': {'pl': {'acc': {'δάκρυα'}, 'nom': {'δάκρυα'}, 'voc': {'δάκρυα'}, 'gen': {'δακρύων'}},
                      'sg': {'gen': {'δακρύου'}, 'nom': {'δάκρυ'}, 'voc': {'δάκρυ'}, 'acc': {'δάκρυ'}}}}
        )

    def test_noun_gegonos(self):
        self.assertDictEqual(
            Noun('γεγονός', gender=NEUT).all(),
            {'neut': {'pl': {'gen': {'γεγονότων'}, 'acc': {'γεγονότα'}, 'nom': {'γεγονότα'}, 'voc': {'γεγονότα'}},
                      'sg': {'gen': {'γεγονότος'}, 'voc': {'γεγονός'}, 'nom': {'γεγονός'}, 'acc': {'γεγονός'}}}}
        )

    def test_noun_fonien(self):
        self.assertDictEqual(
            Noun('φωνήεν', gender=NEUT).all(),
            {'neut': {'pl': {'acc': {'φωνήεντα'}, 'gen': {'φωνηέντων'}, 'nom': {'φωνήεντα'}, 'voc': {'φωνήεντα'}},
                      'sg': {'acc': {'φωνήεν'}, 'gen': {'φωνήεντος'}, 'nom': {'φωνήεν'}, 'voc': {'φωνήεν'}}}},

        )

    def test_noun_oksi(self):
        self.assertDictEqual(
            Noun('οξύ').all(),
            {'neut': {'pl': {'gen': {'οξέων'}, 'voc': {'οξέα'}, 'nom': {'οξέα'}, 'acc': {'οξέα'}},
                      'sg': {'gen': {'οξέος'}, 'voc': {'οξύ'}, 'nom': {'οξύ'}, 'acc': {'οξύ'}}}}
        )

    def test_noun_autokinito(self):
        self.assertDictEqual(
            Noun('αυτοκίνητο').all(),
            {'neut': {'sg': {'nom': {'αυτοκίνητο'}, 'voc': {'αυτοκίνητο'}, 'gen': {'αυτοκινήτου', 'αυτοκίνητου'},
                             'acc': {'αυτοκίνητο'}},
                      'pl': {'nom': {'αυτοκίνητα'}, 'voc': {'αυτοκίνητα'}, 'gen': {'αυτοκινήτων', 'αυτοκίνητων'},
                             'acc': {'αυτοκίνητα'}}}}
        )

    def test_noun_ous(self):
        self.assertDictEqual(
            Noun('ους').all(),
            {'neut': {'pl': {'voc': {'ώτα'}, 'nom': {'ώτα'}, 'gen': {'ώτων'}, 'acc': {'ώτα'}},
                      'sg': {'voc': {'ους'}, 'nom': {'ους'}, 'gen': {'ωτός'}, 'acc': {'ους'}}}}
        )

    def test_noun_hmisi(self):
        self.assertDictEqual(
            Noun('ήμισυ').all(),
            {'neut': {'pl': {'nom': {'ημίσεα'}, 'acc': {'ημίσεα'}, 'voc': {'ημίσεα'}, 'gen': {'ημισέων'}},
                      'sg': {'nom': {'ήμισυ'}, 'gen': {'ημίσεος'}, 'voc': {'ήμισυ'}, 'acc': {'ήμισυ'}}}}
        )

    def test_noun_delear(self):
        self.assertDictEqual(
            Noun('δέλεαρ', gender=NEUT).all(),
            {'neut': {'sg': {'voc': {'δέλεαρ'}, 'nom': {'δέλεαρ'}, 'acc': {'δέλεαρ'}, 'gen': {'δελέατος'}},
                      'pl': {'voc': {'δελέατα'}, 'nom': {'δελέατα'}, 'acc': {'δελέατα'}, 'gen': {'δελεάτων'}}}},
        )

    def test_noun_ekkremon(self):
        self.assertDictEqual(
            Noun('ακρεμών').all(),
            {'masc': {'pl': {'acc': {'ακρεμόνες'},
                             'gen': {'ακρεμόνων'},
                             'nom': {'ακρεμόνες'},
                             'voc': {'ακρεμόνες'}},
                      'sg': {'acc': {'ακρεμόνα'},
                             'gen': {'ακρεμόνος'},
                             'nom': {'ακρεμών'},
                             'voc': {'ακρεμών'}}}}

        )

    def test_noun_bradupous(self):
        self.assertDictEqual(
            Noun('βραδύπους').all(),
            {'masc': {'pl': {'acc': {'βραδύποδες'},
                             'gen': {'βραδυπόδων'},
                             'nom': {'βραδύποδες'},
                             'voc': {'βραδύποδες'}},
                      'sg': {'acc': {'βραδύποδα'},
                             'gen': {'βραδύποδος'},
                             'nom': {'βραδύπους'},
                             'voc': {'βραδύπους'}}}}

        )

    def test_noun_ploutos(self):
        self.assertDictEqual(
            Noun('πλούτος').all(),
            {'masc': {'sg': {'nom': {'πλούτος'}, 'gen': {'πλούτου'}, 'acc': {'πλούτο'}, 'voc': {'πλούτε'}},
                      'pl': {'nom': {''}, 'acc': {''}, 'voc': {''}}},
             'neut': {'pl': {'nom': {'πλούτη'}, 'gen': {'πλουτών'}, 'acc': {'πλούτη'}, 'voc': {'πλούτη'}}}}
        )

    def test_noun_xronos(self):
        self.assertDictEqual(
            Noun('χρόνος').all(),
            {'masc': {'pl': {'nom': {'χρόνοι'}, 'voc': {'χρόνοι'}, 'acc': {'χρόνους'},
                             'gen': {'χρόνων', 'χρονών', 'χρόνω', 'χρονώ'}},
                      'sg': {'nom': {'χρόνος'}, 'gen': {'χρόνου'}, 'voc': {'χρόνε'}, 'acc': {'χρόνο', 'χρόνον'}}},
             'neut': {'pl': {'nom': {'χρόνια'}, 'voc': {'χρόνια'}, 'acc': {'χρόνια'},
                             'gen': {'χρόνων', 'χρονών', 'χρόνω', 'χρονώ'}}}},
            # ic(Noun('χρόνος'))
        )

    def test_noun_farfalo(self):
        self.assertDictEqual(
            Noun('φαρφάλω', gender=FEM).all(),
            {'fem': {'pl': {'acc': {'φαρφάλες'}, 'nom': {'φαρφάλες'}, 'voc': {'φαρφάλες'}},
                     'sg': {'acc': {'φαρφάλω'},
                            'gen': {'φαρφάλως'},
                            'nom': {'φαρφάλω'},
                            'voc': {'φαρφάλω'}}}}

        )

    def test_noun_resepsion(self):
        self.assertDictEqual(
            Noun('ρεσεψιόν', gender=FEM, aklito=True).all(),
            {'fem':
                 {'pl':
                      {'voc': {'ρεσεψιόν'}, 'gen': {'ρεσεψιόν'}, 'nom': {'ρεσεψιόν'}, 'acc': {'ρεσεψιόν'}},
                  'sg':
                      {'voc': {'ρεσεψιόν'}, 'gen': {'ρεσεψιόν'}, 'nom': {'ρεσεψιόν'}, 'acc': {'ρεσεψιόν'}}}}

        )

    def test_noun_aklita_gender_autodetected(self):
        # No gender/aklito passed -- must be picked up from aklita_gender
        # without the caller already knowing the word is indeclinable.
        self.assertDictEqual(
            Noun('σερ').all(),
            {'masc':
                 {'pl':
                      {'voc': {'σερ'}, 'gen': {'σερ'}, 'nom': {'σερ'}, 'acc': {'σερ'}},
                  'sg':
                      {'voc': {'σερ'}, 'gen': {'σερ'}, 'nom': {'σερ'}, 'acc': {'σερ'}}}}
        )

    def test_noun_aklita_gender_wins_over_nouns_masc_fem(self):
        # 5 of the 13 aklita_gender words also sit in the much larger,
        # corpus-derived nouns_masc_fem set (foreign job-title loanwords
        # used with either article but never actually declining, wrongly
        # swept in with genuinely dual-declining native nouns like
        # 'δικαστής'). aklita_gender must win: single gender, same
        # invariant form in every cell, not an incomplete masc+fem split.
        for word in ('μάνατζερ', 'σεφ', 'ντετέκτιβ', 'ντεντέκτιβ', 'ρεπόρτερ'):
            with self.subTest(word=word):
                result = Noun(word).all()
                self.assertEqual(list(result.keys()), ['masc'])
                for number in ('sg', 'pl'):
                    for case in ('nom', 'gen', 'acc', 'voc'):
                        self.assertEqual(result['masc'][number][case], {word})

    def test_noun_kebap(self):
        self.assertDictEqual(
            Noun('κεμπάπ').all(),
            {'neut':
                 {'pl':
                      {'voc': {'κεμπάπ'}, 'gen': {'κεμπάπ'}, 'nom': {'κεμπάπ'}, 'acc': {'κεμπάπ'}},
                  'sg':
                      {'voc': {'κεμπάπ'}, 'gen': {'κεμπάπ'}, 'nom': {'κεμπάπ'}, 'acc': {'κεμπάπ'}}}}
        )

    def test_presbus(self):
        self.assertDictEqual(
            Noun('πρέσβυς', gender=MASC).all(),
            {'masc': {'pl': {'gen': {'πρέσβεων'}, 'nom': {'πρέσβεις'}, 'acc': {'πρέσβεις'}, 'voc': {'πρέσβεις'}},
                      'sg': {'gen': {'πρέσβεως'}, 'nom': {'πρέσβυς'}, 'voc': {'πρέσβυ'}, 'acc': {'πρέσβυν'}}}},

        )

    def test_polis(self):
        self.assertDictEqual(
            Noun('πόλις').all(),
            {'fem': {'sg': {'nom': {'πόλις'}, 'voc': {'πόλι'}, 'gen': {'πόλεως'}, 'acc': {'πόλιν'}},
                     'pl': {'nom': {'πόλεις'}, 'voc': {'πόλεις'}, 'gen': {'πόλεων'}, 'acc': {'πόλεις'}}}}

        )

    def test_ixthus(self):
        self.assertDictEqual(
            Noun('ιχθύς').all(),
            {'masc': {'pl': {'acc': {'ιχθύς'},
                             'gen': {'ιχθύων'},
                             'nom': {'ιχθύες'},
                             'voc': {'ιχθύες'}},
                      'sg': {'acc': {'ιχθύ', 'ιχθύν'},
                             'gen': {'ιχθύος'},
                             'nom': {'ιχθύς'},
                             'voc': {'ιχθύ'}}}}

        )

    def test_presbhs(self):
        self.assertDictEqual(
            Noun('πρέσβης').all(),
            {'fem': {'pl': {'acc': {'πρέσβεις'},
                            'gen': {'πρέσβεων'},
                            'nom': {'πρέσβεις'},
                            'voc': {'πρέσβεις'}},
                     'sg': {'acc': {'πρέσβη'},
                            'gen': {'πρέσβεως'},
                            'nom': {'πρέσβης'},
                            'voc': {'πρέσβη'}}},
             'masc': {'pl': {'acc': {'πρέσβεις'},
                             'gen': {'πρέσβεων'},
                             'nom': {'πρέσβεις'},
                             'voc': {'πρέσβεις'}},
                      'sg': {'acc': {'πρέσβη'},
                             'gen': {'πρέσβη', 'πρέσβεως'},
                             'nom': {'πρέσβης'},
                             'voc': {'πρέσβη'}}}}

        )

    def test_peira(self):
        self.assertDictEqual(
            Noun('ξεχασιά', gender=FEM_SG).all(),
            {'fem': {'pl': {'acc': {''}, 'gen': {''}, 'nom': {''}, 'voc': {''}},
                     'sg': {'acc': {'ξεχασιά'},
                            'gen': {'ξεχασιάς'},
                            'nom': {'ξεχασιά'},
                            'voc': {'ξεχασιά'}}}}

        )

    def test_hydor_is_neuter(self):
        expected = _paradigm('neut', ('ύδωρ', 'ύδατος', 'ύδωρ', 'ύδωρ'), ('ύδατα', 'υδάτων', 'ύδατα', 'ύδατα'))
        self.assertDictEqual(Noun('ύδωρ').all(), expected)
        # the Ancient Greek spelling, as greek-knowledge-eee passes it
        self.assertDictEqual(Noun('ὕδωρ').all(), expected)

    def test_hepar_and_pyr_are_neuter(self):
        for lemmas, nom_sg, gen_sg, nom_pl, gen_pl in ((('ήπαρ', 'ἧπαρ'), 'ήπαρ', 'ήπατος', 'ήπατα', 'ηπάτων'),
                                                       (('πυρ', 'πῦρ'), 'πυρ', 'πυρός', 'πυρά', 'πυρών')):
            expected = _paradigm('neut', (nom_sg, gen_sg, nom_sg, nom_sg), (nom_pl, gen_pl, nom_pl, nom_pl))
            for lemma in lemmas:
                self.assertDictEqual(Noun(lemma).all(), expected)

    def test_learned_nouns_in_ar_and_or_are_neuter(self):
        # ΛΚΝ and the Academy of Athens dictionary: το δέλεαρ, φρέαρ, στέαρ, έαρ, νέκταρ; el.wiktionary: το ήτορ
        for lemma, gen_sg, nom_pl, gen_pl in (('δέλεαρ', 'δελέατος', 'δελέατα', 'δελεάτων'),
                                              ('φρέαρ', 'φρέατος', 'φρέατα', 'φρεάτων'),
                                              ('στέαρ', 'στέατος', '', ''),
                                              ('έαρ', 'έαρος', '', ''),
                                              ('νέκταρ', 'νέκταρος', '', ''),
                                              ('ήτορ', 'ήτορος', '', '')):
            expected = _paradigm('neut', (lemma, gen_sg, lemma, lemma), (nom_pl, gen_pl, nom_pl, nom_pl))
            self.assertDictEqual(Noun(lemma).all(), expected)

    def test_nous_and_plous_with_the_accent_decline_like_without_it(self):
        # the Ancient Greek spellings νοῦς and πλοῦς arrive here as νούς and πλούς
        for plain, spellings in (('νους', ('νούς', 'νοῦς')), ('πλους', ('πλούς', 'πλοῦς'))):
            self.assertIn('masc', Noun(plain).all())
            for spelling in spellings:
                self.assertDictEqual(Noun(spelling).all(), Noun(plain).all())

    def test_a_noun_of_one_syllable_takes_no_accent(self):
        # the Ancient Greek spellings arrive with an accent; with it the engine took them for longer words
        for lemma, gender, singular, plural in (
                ('αἴξ', 'fem', ('αιξ', 'αιγός', 'αίγα', 'αιξ'), ('αίγες', 'αιγών', 'αίγες', 'αίγες')),
                ('νύξ', 'fem', ('νυξ', 'νυκτός', 'νύκτα', 'νυξ'), ('νύκτες', 'νυκτών', 'νύκτες', 'νύκτες')),
                ('πούς', 'masc', ('πους', 'ποδός', 'πόδα', 'πους'), ('πόδες', 'ποδών', 'πόδες', 'πόδες')),
                # ΛΚΝ: η χείρα, χειρός, χείρες, χειρών; ο παις, παίδες, παίδων; η ναυς, νήες. LSJ: ἡ χείρ, ἡ χθών, Attic νεώς, νεῶν
                ('χείρ', 'fem', ('χειρ', 'χειρός', 'χείρα', 'χειρ'), ('χείρες', 'χειρών', 'χείρες', 'χείρες')),
                ('χθών', 'fem', ('χθων', 'χθονός', 'χθόνα', 'χθων'), ('χθόνες', 'χθονών', 'χθόνες', 'χθόνες')),
                ('παῖς', 'masc', ('παις', 'παιδός', 'παίδα', 'παι'), ('παίδες', 'παίδων', 'παίδες', 'παίδες')),
                ('ναῦς', 'fem', ('ναυς', 'νεώς', 'ναυν', 'ναυ'), ('νήες', 'νεών', 'νήες', 'νήες'))):
            self.assertDictEqual(Noun(lemma).all(), _paradigm(gender, singular, plural))
        # Ζεύς must reach the entry that the engine already has for Ζευς
        self.assertDictEqual(Noun('Ζεύς').all(), Noun('Ζευς').all())
        self.assertIn('Διός', Noun('Ζεύς').all()['masc']['sg']['gen'])

    def test_forms_that_the_dictionaries_give(self):
        # Horikov: ο, η βούς, βοός, βουν, βόες; ις, ινός. ΛΚΝ: ο ρους, του ρου; γη has no plural of its own
        cow = (('βους', 'βοός', 'βουν', 'βου'), ('βόες', 'βοών', 'βόες', 'βόες'))
        self.assertDictEqual(Noun('βοῦς').all(), {**_paradigm('masc', *cow), **_paradigm('fem', *cow)})
        no_plural = ('', '', '', '')
        for lemma, gender, singular in (('ρους', 'masc', ('ρους', 'ρου', 'ρου,ρουν', 'ρου')),
                                        ('Ζευς', 'masc', ('Ζευς', 'Διός', 'Δία', 'Ζευ')),
                                        ('Γή', 'fem', ('Γη', 'Γης', 'Γη', 'Γη'))):
            self.assertDictEqual(Noun(lemma).all(), _paradigm(gender, singular, no_plural))
        # ΛΚΝ: εθνικών γαιών; ους, γεν. ωτός, πληθ. ώτα, γεν. ώτων
        for lemma, gender, gen_pl in (('γη', 'fem', 'γαιών'), ('γης', 'fem', 'γαιών'), ('ους', 'neut', 'ώτων'), ('ἴς', 'fem', 'ινών')):
            self.assertEqual({gen_pl}, Noun(lemma).all()[gender]['pl']['gen'])
        self.assertEqual({'ινός'}, Noun('ἴς').all()['fem']['sg']['gen'])

    def test_a_word_with_synizesis_keeps_its_accent(self):
        for lemma in ('γριά', 'τσάι', 'σόι'):
            noun_all = Noun(lemma).all()
            self.assertEqual({lemma}, set().union(*(numbers['sg']['nom'] for numbers in noun_all.values())))

    def test_a_compound_keeps_the_accent_of_its_last_syllable(self):
        # the prefix step looks up the rest of the word, here one syllable (γκόλ, φίλμ)
        self.assertEqual({'αυτογκόλ'}, Noun('αυτογκόλ').all()['neut']['sg']['nom'])
        self.assertEqual({'μικροφίλμ'}, Noun('μικροφίλμ').all()['neut']['pl']['gen'])

    def test_a_call_leaves_the_irregular_noun_table_as_it_was(self):
        # βους has two genders; βράχος has two plurals, and the second one adds a neuter to the gender list
        Noun('βους', gender=MASC)
        Noun('Βους', proper_name=True)
        Noun('βράχος').all()
        cows = Noun('βους').all()
        self.assertEqual({FEM, MASC}, set(cows))
        self.assertEqual({'βους'}, cows[MASC]['sg']['nom'])
        self.assertEqual([MASC], Noun('βράχος').basic_forms['genders'])

    def test_a_noun_of_one_syllable_without_a_known_stem_stays_as_it_is(self):
        # not of the πόλις type: 2.2.2 left the accented spelling alone
        for lemma, plain in (('δίς', 'δις'), ('τίς', 'τις'), ('μις', 'μις')):
            noun_all = Noun(lemma).all()
            self.assertEqual({plain}, _all_forms(noun_all), lemma)
        self.assertEqual({'neut'}, set(Noun('δίς').all()))  # ΛΚΝ: το δις
        Noun('Λωψ').all()  # the word list has Λοπός: a stem in -οπ was found, then no gender, then ValueError

    def test_vocative_of_one_syllable_in_r_or_n_is_the_nominative(self):
        # Smyth 249 and 259: ὦ θήρ, ὦ ῥίς, but the bare stem in a longer word (ὦ ῥῆτορ)
        self.assertDictEqual(Noun('θήρ').all(),
                             _paradigm('masc', ('θηρ', 'θηρός', 'θήρα', 'θηρ'), ('θήρες', 'θηρών', 'θήρες', 'θήρες')))
        self.assertDictEqual(Noun('ῥίς').all(),
                             _paradigm('fem', ('ρις', 'ρινός', 'ρίνα', 'ρις'), ('ρίνες', 'ρινών', 'ρίνες', 'ρίνες')))
        for lemma, gender, vocative in (('ἴς', 'fem', 'ις'), ('ρήτωρ', 'masc', 'ρήτορ')):
            self.assertEqual({vocative}, Noun(lemma).all()[gender]['sg']['voc'], lemma)

    def test_stems_of_nouns_of_one_syllable(self):
        # LSJ: ἡ κλείς, κλειδός; Smyth 248: a stem in ιδ drops the δ in the vocative; Smyth 304-305: a participle of one syllable keeps the accent on the stem (ὄντος, ὄντων)
        for spellings, gender, singular, plural in (
                (('κλείς', 'κλεις'), 'fem', ('κλεις', 'κλειδός', 'κλείδα', 'κλει'), ('κλείδες', 'κλειδών', 'κλείδες', 'κλείδες')),
                (('δρῶν', 'δρων'), 'masc', ('δρων', 'δρώντος', 'δρώντα', 'δρων'), ('δρώντες', 'δρώντων', 'δρώντες', 'δρώντες')),
                (('ὤν', 'ων'), 'masc', ('ων', 'όντος', 'όντα', 'ων'), ('όντες', 'όντων', 'όντες', 'όντες')),
                (('Κλείς', 'Κλεις'), 'fem', ('Κλεις', 'Κλειδός', 'Κλείδα', 'Κλει'), ('Κλείδες', 'Κλειδών', 'Κλείδες', 'Κλείδες'))):
            for lemma in spellings:
                self.assertDictEqual(Noun(lemma).all(), _paradigm(gender, singular, plural))

    def test_a_neuter_participle_of_one_syllable_has_the_plural_in_a(self):
        # τὸ δρῶν, τὰ δρῶντα: the table row is for the masculine
        for lemma, singular, plural in (('δρῶν', ('δρων', 'δρώντος'), ('δρώντα', 'δρώντων')), ('ων', ('ων', 'όντος'), ('όντα', 'όντων'))):
            nom, gen = singular
            self.assertDictEqual(Noun(lemma, gender=NEUT).all(), _paradigm('neut', (nom, gen, nom, nom), (plural[0], plural[1], plural[0], plural[0])))

    def test_the_muscle_and_the_oak_decline_as_the_dictionary_says(self):
        # ΛΚΝ: μυς ο, μυός, μύες, μυών, αιτ. μυς; Academy of Athens: gen. μυ, learned μυός; LSJ: acc. sg. μῦν; δρυς η, δρυός, δρυ, δρύες, δρυών, αιτ. δρυς
        for spellings, gender, singular, plural in (
                (('μῦς', 'μυς'), 'masc', ('μυς', 'μυός,μυ', 'μυ,μυν', 'μυ'), ('μύες', 'μυών', 'μυς', 'μύες')),
                (('δρῦς', 'δρυς'), 'fem', ('δρυς', 'δρυός', 'δρυ', 'δρυ'), ('δρύες', 'δρυών', 'δρυς', 'δρύες')),
                (('Μυς',), 'masc', ('Μυς', 'Μυός,Μυ', 'Μυ', 'Μυ'), ('Μύες', 'Μυών', 'Μυς', 'Μύες')),
                (('Δρυς',), 'fem', ('Δρυς', 'Δρυός', 'Δρυ', 'Δρυ'), ('Δρύες', 'Δρυών', 'Δρυς', 'Δρύες'))):
            for lemma in spellings:
                self.assertDictEqual(Noun(lemma).all(), _paradigm(gender, singular, plural))

    def test_a_noun_of_one_syllable_of_the_third_declension(self):
        # LSJ: φώρ φωρός, σκώψ σκωπός, κλώψ κλωπός, κτείς κτενός (ὁ), δαίς δαιτός, Κήρ Κηρός (ἡ), Τρώς Τρωός, Τρώων (ὁ); Smyth 249a: a stem in ιτ drops the τ in the vocative
        for lemma, gender, singular, plural in (
                ('φώρ', 'masc', ('φωρ', 'φωρός', 'φώρα', 'φωρ'), ('φώρες', 'φωρών', 'φώρες', 'φώρες')),
                ('σκώψ', 'masc', ('σκωψ', 'σκωπός', 'σκώπα', 'σκωψ'), ('σκώπες', 'σκωπών', 'σκώπες', 'σκώπες')),
                ('κλώψ', 'masc', ('κλωψ', 'κλωπός', 'κλώπα', 'κλωψ'), ('κλώπες', 'κλωπών', 'κλώπες', 'κλώπες')),
                ('κτείς', 'masc', ('κτεις', 'κτενός', 'κτένα', 'κτεις'), ('κτένες', 'κτενών', 'κτένες', 'κτένες')),
                ('δαίς', 'fem', ('δαις', 'δαιτός', 'δαίτα', 'δαι'), ('δαίτες', 'δαιτών', 'δαίτες', 'δαίτες')),
                ('Κήρ', 'fem', ('Κηρ', 'Κηρός', 'Κήρα', 'Κηρ'), ('Κήρες', 'Κηρών', 'Κήρες', 'Κήρες')),
                ('Τρώς', 'masc', ('Τρως', 'Τρωός', 'Τρώα', 'Τρως'), ('Τρώες', 'Τρώων', 'Τρώες', 'Τρώες'))):
            for spelling in (lemma, remove_all_diacritics(lemma)):
                self.assertDictEqual(Noun(spelling).all(), _paradigm(gender, singular, plural), spelling)
        forms = ('θις', 'θινός', 'θίνα', 'θις'), ('θίνες', 'θινών', 'θίνες', 'θίνες')
        for spelling in ('θίς', 'θις'):  # LSJ: ὁ and ἡ
            self.assertDictEqual(Noun(spelling).all(), {**_paradigm('masc', *forms), **_paradigm('fem', *forms)}, spelling)

    def test_the_capital_fish_has_the_learned_accusative_plural_too(self):
        # ΛΚΝ and Academy of Athens: τους ιχθύς; the lowercase word is in test_ixthus
        self.assertDictEqual(Noun('Ιχθύς').all(), _paradigm('masc', ('Ιχθύς', 'Ιχθύος', 'Ιχθύ', 'Ιχθύ'), ('Ιχθύες', 'Ιχθύων', 'Ιχθύς', 'Ιχθύες')))

    def test_a_noun_in_ys_that_the_dictionary_gives_as_feminine(self):
        # LSJ: ἡ ἰσχύς, ὀσφῦς, ἰλύς, πληθύς, νηδύς, ὀφρῦς, ἀχλύς, πίτυς, Ἐρινύς, χέλυς, γένυς, κλειτύς; Academy of Athens: η ισχύς, οσφύς, ιλύς, οφρύς
        for lemma in ('ισχύς', 'οσφύς', 'ιλύς', 'πληθύς', 'νηδύς', 'οφρύς', 'αχλύς', 'πίτυς', 'Ερινύς', 'ερινύς', 'χέλυς', 'γένυς', 'κλιτύς', 'κλειτύς', 'Ισχύς', 'Οσφύς'):
            self.assertEqual({'fem'}, set(Noun(lemma).all()), lemma)
        self.assertDictEqual(Noun('ισχύς').all(), _paradigm('fem', ('ισχύς', 'ισχύος', 'ισχύ', 'ισχύ'), ('ισχύες', 'ισχύων', 'ισχύες', 'ισχύες')))
        self.assertEqual({'masc'}, set(Noun('ιχθύς').all()))
        self.assertEqual({'masc'}, set(Noun('ισχύς', gender=MASC).all()))  # an explicit gender still wins

    def test_a_noun_of_one_syllable_takes_no_type_of_a_longer_word(self):
        # no -εως, no neuter in -ους, no plural-only form and no guessed neuter in -υ
        for lemma, form in (('Φές', 'Φες'), ('Ζές', 'Ζες'), ('ύ', 'υ')):
            paradigm = Noun(lemma).all()
            self.assertEqual(_all_forms(paradigm) - {''}, {form}, lemma)
        for lemma in ('σή', 'τση'):
            feminine = Noun(lemma).all()['fem']
            self.assertEqual(feminine['sg']['gen'], {lemma.replace('ή', 'η') + 'ς'}, lemma)
            self.assertEqual(feminine['pl']['nom'], {lemma.replace('ή', 'η')[:-1] + 'ες'}, lemma)
        for lemma in ('νες', 'Φες'):  # an explicit neuter must not bring the -ους type back
            self.assertDictEqual(Noun(lemma, gender=NEUT).all(), Noun(lemma).all(), lemma)

    def test_the_accent_rule_holds_in_every_form_of_a_noun_of_one_syllable(self):
        # one syllable takes no accent, a longer form takes one
        for lemma in ('μάς', 'γκρά', 'θής', 'Λύς', 'πρών', 'ζεύς'):
            for form in _all_forms(Noun(lemma).all()) - {''}:
                if count_syllables(form, true_syllabification=False) == 1:
                    self.assertEqual(remove_all_diacritics(form), form, lemma)
                else:
                    self.assertIsNotNone(where_is_accent(form, true_syllabification=False), f'{lemma}: {form}')

    def test_a_capital_accented_vowel_before_a_vowel_keeps_its_accent(self):
        # two syllables as typed; the accent library counts one when the first letter is a capital
        self.assertDictEqual(Noun('Όη').all(), _paradigm('fem', ('Όη', 'Όης', 'Όη', 'Όη'), ('Οές', 'Οών', 'Οές', 'Οές')))
        self.assertDictEqual(Noun('Άικ').all(), _paradigm('neut', ('Άικ',) * 4, ('Άικ',) * 4))

    def test_a_capital_letter_does_not_change_the_number_of_syllables(self):
        # the accent library counts Άις as one syllable and άις as two; 2.2.2 declines both alike
        for lemma in ('Άις', 'Όις'):
            for gender in (None, MASC, FEM, NEUT):
                small = Noun(lemma.lower(), gender=gender).all()
                capital = {g: {n: {c: {f.capitalize() for f in forms} for c, forms in cases.items()} for n, cases in numbers.items()}
                           for g, numbers in small.items()}
                self.assertDictEqual(Noun(lemma, gender=gender).all(), capital, f'{lemma} {gender}')

    def test_flas_is_indeclinable(self):
        # ΛΚΝ: φλας το (άκλ.)
        for lemma in ('φλας', 'Φλας'):
            self.assertDictEqual(Noun(lemma).all(), _paradigm('neut', (lemma,) * 4, (lemma,) * 4), lemma)

    def test_kyon_has_the_accents_of_the_dictionary(self):
        # ΛΚΝ: κύων ο, γεν. κυνός, αιτ. κύνα, πληθ. κύνες, γεν. κυνών
        self.assertDictEqual(Noun('κύων').all(), _paradigm('masc', ('κύων', 'κυνός', 'κύνα', 'κύων'), ('κύνες', 'κυνών', 'κύνες', 'κύνες')))

    def test_polytonic_basic_forms_give_monotonic_forms(self):
        # 2.2.2 gave ἄνθρωπος beside ανθρώπων in one table
        basic = {'nom_sg': 'ἄνθρωπος', 'gen_sg': 'ἀνθρώπου', 'nom_pl': 'ἄνθρωποι', 'genders': [MASC]}
        paradigm = Noun('ἄνθρωπος', basic_forms=basic).all()
        self.assertEqual({'άνθρωπος'}, paradigm[MASC]['sg']['nom'])
        self.assertEqual({'ανθρώπων'}, paradigm[MASC]['pl']['gen'])
        self.assertEqual([], [form for form in _all_forms(paradigm) if any('\u1f00' <= char <= '\u1fff' for char in form)])
