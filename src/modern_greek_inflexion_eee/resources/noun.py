from .variables import *
import os, pickle

this_dir, this_filename = os.path.split(__file__)

"""
     should use this list only if there is no other option, it's too small, but it's better than nothing. 
        Nouns have aklito flag you should use instead (if possible)
"""

n_grammar_lists_path = os.path.join(this_dir, 'lists', 'noun_grammar_lists.pickle')

n_nouns_masc_fem = os.path.join(this_dir, 'lists', 'nouns_masc_fem.pickle')

noun_grammar_lists = pickle.load(open(n_grammar_lists_path, 'rb'))

nouns_masc_fem = pickle.load(open(n_nouns_masc_fem, 'rb'))


aklita_gender = {'μαδιάμ': FEM, 'μωάμεθ': MASC, 'μάνατζερ': MASC, 'σερ': MASC, 'σεφ': MASC,
                 'ντετέκτιβ': MASC, 'ντεντέκτιβ': MASC, 'ρεπόρτερ': MASC, 'πλαζ': FEM,
                 'σεζόν': FEM, 'σπεσιαλιτέ': FEM, 'ρεσεψιόν': FEM, 'κεμπάπ': NEUT, 'φλας': NEUT}

irregular_nouns = {'σέβας': {NOM_SG: 'σέβας', NOM_PL: 'σέβη', GEN_SG: '', GENDERS: [NEUT]},
                   'σέλας': {NOM_SG: 'σέλας', NOM_PL: 'σέλατα,σέλαα', GEN_SG: 'σέλατος,σέλαος', GENDERS: [NEUT]},
                   'δείλι': {NOM_SG: 'δείλι', NOM_PL: '', GEN_SG: '', GENDERS: [NEUT]},
                   'Πάσχα': {NOM_SG: 'Πάσχα', NOM_PL: '', GEN_SG: '', GENDERS: [NEUT]},
                   'δόρυ': {NOM_SG: 'δόρυ', NOM_PL: 'δόρατα', GEN_SG: 'δόρατος', GENDERS: [NEUT]},
                   'ήμισυ': {NOM_SG: 'ήμισυ', NOM_PL: 'ημίσεα', GEN_SG: 'ημίσεος', GENDERS: [NEUT]},
                   'γης': {NOM_SG: 'γης', NOM_PL: 'γαίες', GEN_SG: 'γης', GENDERS: [FEM]},
                   'γη': {NOM_SG: 'γη', NOM_PL: 'γαίες', GEN_SG: 'γης', GENDERS: [FEM]},
                   'αλλάς': {NOM_SG: 'αλλάς', NOM_PL: 'αλλάντες', GEN_SG: 'αλλάντος', GENDERS: [MASC]},
                   'χρως': {NOM_SG: 'χρως', NOM_PL: '', GEN_SG: 'χρωτός,χρωός', GENDERS: [MASC]},
                   'μάνα': {NOM_SG: 'μάνα', NOM_PL: 'μάνες,μανάδες', GEN_SG: 'μάνας', GENDERS: [FEM]},
                   'πλάνης': {NOM_SG: 'πλάνης', NOM_PL: 'πλάνητες', GEN_SG: 'πλάνητος', GENDERS: [MASC, FEM]},
                   'άστυ': {NOM_SG: 'άστυ', NOM_PL: 'άστη', GEN_SG: 'άστεως', GENDERS: [NEUT]},
                   'βράδυ': {NOM_SG: 'βράδυ', NOM_PL: 'βράδια', GEN_SG: 'βραδιού', GENDERS: [NEUT]},
                   'στάχυ': {NOM_SG: 'στάχυ', NOM_PL: 'στάχυα', GEN_SG: 'σταχυού', GENDERS: [NEUT]},
                   'δίχτυ': {NOM_SG: 'δίχτυ', NOM_PL: 'δίχτυα', GEN_SG: 'διχτυού', GENDERS: [NEUT]},
                   'δάκρυ': {NOM_SG: 'δάκρυ', NOM_PL: 'δάκρυα', GEN_SG: 'δακρύου', GENDERS: [NEUT]},
                   'ύδωρ': {NOM_SG: 'ύδωρ', NOM_PL: 'ύδατα', GEN_SG: 'ύδατος', GENDERS: [NEUT]},
                   'ήπαρ': {NOM_SG: 'ήπαρ', NOM_PL: 'ήπατα', GEN_SG: 'ήπατος', GENDERS: [NEUT]},
                   'πυρ': {NOM_SG: 'πυρ', NOM_PL: 'πυρά', GEN_SG: 'πυρός', GENDERS: [NEUT]},
                   # learned nouns in -αρ and -ορ: without an entry a noun in -ρ is taken for masculine
                   'δέλεαρ': {NOM_SG: 'δέλεαρ', NOM_PL: 'δελέατα', GEN_SG: 'δελέατος', GENDERS: [NEUT]},
                   'φρέαρ': {NOM_SG: 'φρέαρ', NOM_PL: 'φρέατα', GEN_SG: 'φρέατος', GENDERS: [NEUT]},
                   'στέαρ': {NOM_SG: 'στέαρ', NOM_PL: '', GEN_SG: 'στέατος', GENDERS: [NEUT]},
                   'έαρ': {NOM_SG: 'έαρ', NOM_PL: '', GEN_SG: 'έαρος', GENDERS: [NEUT]},
                   'νέκταρ': {NOM_SG: 'νέκταρ', NOM_PL: '', GEN_SG: 'νέκταρος', GENDERS: [NEUT]},
                   'ήτορ': {NOM_SG: 'ήτορ', NOM_PL: '', GEN_SG: 'ήτορος', GENDERS: [NEUT]},
                   # one-syllable nouns that the rules give the wrong gender or the wrong forms
                   'χειρ': {NOM_SG: 'χειρ', NOM_PL: 'χείρες', GEN_SG: 'χειρός', GENDERS: [FEM]},
                   'χθων': {NOM_SG: 'χθων', NOM_PL: 'χθόνες', GEN_SG: 'χθονός', GENDERS: [FEM]},
                   'παις': {NOM_SG: 'παις', NOM_PL: 'παίδες', GEN_SG: 'παιδός', GENDERS: [MASC]},
                   'ναυς': {NOM_SG: 'ναυς', NOM_PL: 'νήες', GEN_SG: 'νεώς', GENDERS: [FEM]},
                   'βους': {NOM_SG: 'βους', NOM_PL: 'βόες', GEN_SG: 'βοός', GENDERS: [MASC, FEM]},
                   'ρους': {NOM_SG: 'ρους', NOM_PL: '', GEN_SG: 'ρου', GENDERS: [MASC]},
                   'Γη': {NOM_SG: 'Γη', NOM_PL: '', GEN_SG: 'Γης', GENDERS: [FEM]},
                   'άλως': {NOM_SG: 'άλως', NOM_PL: '', GEN_SG: 'άλω', GENDERS: [FEM]},
                   'πρωί': {NOM_SG: 'πρωί', NOM_PL: 'πρωινά', GEN_SG: 'πρωινού', GENDERS: [NEUT]},
                   'βράχος': {NOM_SG: 'βράχος', NOM_PL: 'βράχοι,βράχια', GEN_SG: 'βράχου', GENDERS: [MASC]},
                   'λόγος': {NOM_SG: 'λόγος', NOM_PL: 'λόγοι,λόγια', GEN_SG: 'λόγου', GENDERS: [MASC]},
                   'σανός': {NOM_SG: 'σανός', NOM_PL: 'σανά', GEN_SG: 'σάνου', GENDERS: [MASC]},
                   'χρόνος': {NOM_SG: 'χρόνος', NOM_PL: 'χρόνοι,χρόνια', GEN_SG: 'χρόνου', GENDERS: [MASC]},
                   'λαιμός': {NOM_SG: 'λαιμός', NOM_PL: 'λαιμοί,λαιμά', GEN_SG: 'λαιμού', GENDERS: [MASC]},
                   'πλούτος': {NOM_SG: 'πλούτος', NOM_PL: ',πλούτη', GEN_SG: 'πλούτου', GENDERS: [MASC]},
                   'καπνός': {NOM_SG: 'καπνός', NOM_PL: 'καπνοί,καπνά', GEN_SG: 'καπνού', GENDERS: [MASC]},
                   'νιότη': {NOM_SG: 'νιότη', NOM_PL: ',νιότα', GEN_SG: 'νιότης', GENDERS: [MASC]},
                   'γάλα': {NOM_SG: 'γάλα', NOM_PL: 'γάλατα,γάλακτα', GEN_SG: 'γάλατος', GENDERS: [MASC]},
                   'εσπέρας': {NOM_SG: 'εσπέρας', NOM_PL: '', GEN_SG: '', GENDERS: [MASC]},
                   'Γης': {NOM_SG: 'Γης', NOM_PL: 'Γαίες', GEN_SG: 'Γης', GENDERS: [FEM]},
                   'γυνή': {NOM_SG: 'γυνή', NOM_PL: 'γυναίκες', GEN_SG: 'γυναικός', GENDERS: [FEM]},
                   'Ζευς': {NOM_SG: 'Ζευς', NOM_PL: '', GEN_SG: 'Διός', GENDERS: [MASC]},
                   'μις': {NOM_SG: 'μις', NOM_PL: 'μις', GEN_SG: 'μις', GENDERS: [MASC]},
                   'συς': {NOM_SG: 'συς', NOM_PL: 'σύες', GEN_SG: 'συός', GENDERS: [MASC]},
                   # one syllable: Smyth 304-305 ὤν, ὄντος and the participles like it
                   'δρων': {NOM_SG: 'δρων', NOM_PL: 'δρώντες', GEN_SG: 'δρώντος', GENDERS: [MASC]},
                   'ων': {NOM_SG: 'ων', NOM_PL: 'όντες', GEN_SG: 'όντος', GENDERS: [MASC]},
                   # ΛΚΝ, LSJ: η δρυς, δρυός; a capital Κλείς is the same noun as κλείς
                   'δρυς': {NOM_SG: 'δρυς', NOM_PL: 'δρύες', GEN_SG: 'δρυός', GENDERS: [FEM]},
                   'Κλεις': {NOM_SG: 'Κλεις', NOM_PL: 'Κλείδες', GEN_SG: 'Κλειδός', GENDERS: [FEM]},
                   'Δρυς': {NOM_SG: 'Δρυς', NOM_PL: 'Δρύες', GEN_SG: 'Δρυός', GENDERS: [FEM]},
                   # LSJ: these keep their own stem; ΛΚΝ: το δις
                   'φωρ': {NOM_SG: 'φωρ', NOM_PL: 'φώρες', GEN_SG: 'φωρός', GENDERS: [MASC]},
                   'σκωψ': {NOM_SG: 'σκωψ', NOM_PL: 'σκώπες', GEN_SG: 'σκωπός', GENDERS: [MASC]},
                   'κλωψ': {NOM_SG: 'κλωψ', NOM_PL: 'κλώπες', GEN_SG: 'κλωπός', GENDERS: [MASC]},
                   'κτεις': {NOM_SG: 'κτεις', NOM_PL: 'κτένες', GEN_SG: 'κτενός', GENDERS: [MASC]},
                   'δαις': {NOM_SG: 'δαις', NOM_PL: 'δαίτες', GEN_SG: 'δαιτός', GENDERS: [FEM]},
                   'θις': {NOM_SG: 'θις', NOM_PL: 'θίνες', GEN_SG: 'θινός', GENDERS: [MASC, FEM]},
                   'Κηρ': {NOM_SG: 'Κηρ', NOM_PL: 'Κήρες', GEN_SG: 'Κηρός', GENDERS: [FEM]},
                   'Τρως': {NOM_SG: 'Τρως', NOM_PL: 'Τρώες', GEN_SG: 'Τρωός', GENDERS: [MASC]},
                   'δις': {NOM_SG: 'δις', NOM_PL: 'δις', GEN_SG: 'δις', GENDERS: [NEUT]},

                   }

# LSJ: ἡ; the other nouns in -υς are masculine unless the caller says otherwise
feminine_ys = {'ισχύς', 'οσφύς', 'ιλύς', 'πληθύς', 'νηδύς', 'οφρύς', 'αχλύς', 'πίτυς', 'ερινύς',
               'χέλυς', 'γένυς', 'κλιτύς', 'κλειτύς'}

irregular_gen_sg = {'πατέρας': 'πατρός,πατέρα', 'κύων': 'κυνός', 'πατήρ': 'πατρός', 'γάλα': 'γάλατος,γάλακτος',
                    'μυς': 'μυός,μυ', 'Μυς': 'Μυός,Μυ'}  # Academy of Athens: του μυ, learned μυός

irregular_voc_sg = {'πατέρας': 'πάτερ,πατέρα', 'πατήρ': 'πάτερ', 'γυνή': 'γύναι', 'Τρως': 'Τρως'}

irregular_acc_sg = {'ναυς': 'ναυν', 'βους': 'βουν', 'Ζευς': 'Δία', 'Τρως': 'Τρώα'}
# ΛΚΝ: τους ιχθύς, τους μυς, τις δρυς
irregular_acc_pl = {word: word for word in ('ιχθύς', 'Ιχθύς', 'μυς', 'δρυς', 'Μυς', 'Δρυς')}
irregular_gen_pl = {'Τρως': 'Τρώων', 'κύων': 'κυνών', 'ναυς': 'νεών', 'γη': 'γαιών', 'γης': 'γαιών', 'Γης': 'Γαιών', 'ους': 'ώτων', 'δρων': 'δρώντων', 'ων': 'όντων', 'χρόνος': 'χρόνων,χρονών,χρόνω,χρονώ'}

irregular_3rd_decl_roots = {'απτέρυξ': 'απτέρυγ', 'κύων': 'κύν', 'είρων': 'είρων', 'ινδικτιών': 'ινδικτιών',
                            'πατήρ': 'πατέρ', 'δρυς': 'δρυ', 'ισχύς': 'ισχύ', "οξύ": "οξέ", 'μήκων': 'μήκων',
                            'ους': 'ωτ', 'ρις': 'ριν', 'ις': 'ιν'}

plur_tant_neut = ('Χριστούγεννα', 'χριστούγεννα', 'νιάτα', 'βαλκάνια', 'Ιωάννινα', 'Γιάννενα', 'Γιάννινα')
