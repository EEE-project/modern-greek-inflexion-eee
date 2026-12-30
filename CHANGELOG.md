# Changelog

 * 2.2.3 (EEE) Fixed Noun('ύδωρ').all() declining the neuter ύδωρ as a masculine noun: it gave acc sg "ύδατα", voc sg "ύδορ" and nom/acc/voc pl "ύδατες", and now gives ύδωρ, ύδωρ and ύδατα, under 'neut'. Root cause: create_noun_basic.py gives every noun in -ρ with no known gender the masculine gender. ύδωρ now has its own entry in irregular_nouns (resources/noun.py).
 * 2.2.2 (EEE) Fixed the prefix missing from 15 passive imperative cells of 6 prefixed verbs: 3 cells in present > passive > imp > pl > sec and 12 cells in conjunctive > passive > imp > sg/pl > sec. The cells are listed in resources/verb.py (prefixed_passive_imperatives); Verb().all(), create_imperfect_forms() and create_conjunctive() return them. These forms are provisional: not yet checked against an outside source for every cell. A cell that holds only the empty string is now an empty set, so Verb().all() no longer shows an empty string as a form. Fixed the imperfect depending on Python's hash seed for 13 verbs (αλληλεξαρτώμαι, αναθυμώ, αναρριχώμαι, αποκοιμιέμαι, αποκοιμώμαι, απορροφώμαι, γδάρω, καταλυπώ, λυπώ, μισιέμαι, μισώ, τριτεγγυώ, υπερπηδώμαι): Verb().all() now gives the same forms in every run. For λυπώ, καταλυπώ and αναθυμώ the passive imperfect is now the -άμαι type (λυπόμουν, not λυπούμουν). Forms that earlier versions gave only in some runs, and that an outside source supports, are now in every run: -όμουνα, -όσουνα, -ότανε and -όντουσαν for αλληλεξαρτώμαι, αναρριχώμαι, αποκοιμώμαι, απορροφώμαι, υπερπηδώμαι and τριτεγγυώ; μισούντο for μισώ and μισιέμαι; and the 1st person plural λυπούμασταν, καταλυπούμασταν and αναθυμούμασταν. The other forms of earlier runs are gone: forms with a wrong accent or stem; the rest of the -ούμουν series of the three verbs (-ούνταν stays in the 3rd person plural); for αποκοιμιέμαι, forms with the endings of another conjugation (for example αποκοιμέμην); for γδάρω, εγδάραμε, εγδάρατε and εγδάρανε, which keep the augment without the stress; and μισούτο.
 * 2.2.1 (EEE) Fixed Verb() giving an empty string beside a real form in the same cell: the empty string is now dropped when a real form is there. For example, in the passive imperative 2nd singular (conjunctive > passive > imp > sg > sec), Verb('συμβουλεύομαι').all() gave {'', 'συμβουλέψου'} and now gives {'συμβουλέψου'}. A cell that holds only the empty string still holds it, as the no-form marker.
 * 2.2.0 (EEE) Added a CON2A_ACT_MODAL conjugation class: recognize_active_non_past_conjugation() now returns it for a modally cited contracted -άω verb (e.g. φυσάει), which previously came back as CON2A_ACT, the same class a regular φυσάω citation gets. Code that needs to know whether a verb was cited modally now reads it off the conjugation class instead of re-checking the citation's -άει ending. A two-syllable citation (πάει → πάω) still resolves to CON2C_ACT. Verb().all() output is unchanged.
 * 2.1.10 (EEE) Fixed create_all_basic_forms() raising an uncaught IndexError (`adj[-3]` on a 2-character stem) for any 2-character -ός/-ος-shaped word -- e.g. Pronoun('ὅς').all() (the Ancient Greek relative pronoun, normalized to 'ός' by convert_to_monotonic) crashed instead of returning a clean rejection. Discovered live via greek-knowledge-eee's real gap-filler pilot run, which tries every course-vocabulary pronoun lemma against the Modern Greek backend to see what sticks. Root cause: the -ός/-ος branch's feminine-form heuristics (several checks of adj[-3], deciding -η vs -α) all assume at least one letter before the ending, which a 2-character input structurally can't have. Distinct from 2.1.5's Adjective()/_PRONOUN_ONLY_LEMMAS guard: that only protects Adjective's own entry point, not Pronoun's direct call into create_all_basic_forms() via create_pron_basic.py, which is the actual path ὅς/ός crashes through -- a name-based blocklist wouldn't have caught this one. Fixed with a length check at the top of the branch, raising the same NotLegalAdjectiveException every other unhandled shape in this function already uses. Verified: Adjective('ός')/Adjective('ος') and Pronoun('ὅς').all() now raise NotLegalAdjectiveException cleanly instead of crashing. Also fixed two more instances of the same class of bug, found auditing the rest of this call chain for the identical shape once the ὅς case above was understood: (1) create_pron_decl.py's create_all_pron_forms() had a bare `raise ValueError` (no message, no purpose-built class) as its catch-all for any masc value matching none of its many hardcoded pronoun patterns -- e.g. Pronoun('σύ')/Pronoun('τίς')/Pronoun('μιν')/Pronoun('ὅδε').all() (Ancient Greek personal/interrogative/relative pronouns with no Modern Greek reflex) all hit it, indistinguishable by type from any other ValueError this call chain might raise for an unrelated reason -- fixed by adding a purpose-built NotLegalPronounException (exceptions.py) and raising that instead, matching every other "not a legal word of this class" signal in this library; (2) create_all_basic_forms()'s -ούς branch (`elif adj[-3:] == 'ούς':`) had the identical unguarded-adj[-4]-access hazard as the -ός/-ος branch above, for a 3-character -ούς-shaped word -- e.g. create_all_basic_forms('ούς') raised an uncaught IndexError -- fixed with the same length-guard pattern, raising NotLegalAdjectiveException. (The unaccented -ους branch is a separate code path with no such check, so plain 'ους' was never affected.) Verified: Pronoun('σύ')/Pronoun('τίς')/Pronoun('μιν')/Pronoun('ὅδε').all() now raise NotLegalPronounException, Adjective('ούς') now raises NotLegalAdjectiveException, both cleanly instead of crashing; full suite (549 tests, 5 subtests) unaffected.
 * 2.1.9 (EEE) Fixed Verb() producing no conjunctive/aorist forms at all, for any person, when a contracted -άω/-ώ verb (e.g. φυσάω "to blow") is cited modally by its 3rd-singular surface form (φυσάει) the same way genuinely impersonal verbs like βρέχω/βρέχει are -- e.g. Verb('φυσάει').all()['conjunctive'] was {} instead of the correct {'active': {'ind': {'sg': {'ter': {'φυσήσει', 'φυσήξει'}}}}}. Root cause: recognize_active_non_past_conjugation.py's modal-citation branch (any "-ει"/"-εί" ending) unconditionally assumed simple, non-contracted -ω verb shape (CON1_ACT_MODAL/CON2_ACT_MODAL) with no detection for the contracted case -- the wrong root/conjugation class then fed into create_regular_perf_root() produced nothing. Fixed by recognizing the "-άει" shape specifically (accented alpha immediately before "ει", which only a contracted verb's 3rd singular produces -- confirmed via corpus survey that checking "does stem+ω exist in the corpus" alone is NOT a safe gate, since e.g. βρέχ+ω=βρέχω and συμβαίν+ω=συμβαίνω are also real corpus words despite being genuine CON1 modal verbs) and recursing through the already-correct non-modal CON2A_ACT recognition path. Also fixed two bugs this surfaced: create_basic_conjunctive_forms.py's modal branch only ever appended the "-ει"/"-εί" ending to the LAST of multiple comma-separated competing stems (e.g. φυσήσ,φυσήξ), leaving earlier ones as bare, suffix-less stems; and create_all_present_personal_forms.py's own modal check (con_ind == CON1_ACT_MODAL) didn't recognize the new CON2A_ACT-classified modal case, so present tense briefly regressed to generating a full 6-person paradigm instead of staying 3rd-singular-only for the modal citation -- fixed by additionally checking the original citation's own "-άει" shape, since CON2A_ACT alone is ambiguous between a modal citation and a genuinely regular one (e.g. φυσάω itself, which must stay fully conjugated). Verified against the working βρέχει/φαίνεται/συμβαίνει/δει modal-verb tests (all still pass, confirming CON1/CON2-class modal verbs are completely unaffected) plus new tests for φυσάει, πονάει, ξεχνάει. A separate, pre-existing, unrelated bug was found and fixed alongside this one: paratatikos (imperfect) generation for a modal verb with 2+ competing basic forms was non-deterministic, depending on Python's per-process set iteration order -- confirmed via `git stash` to reproduce identically with none of this fix's other changes applied. For φυσάει specifically, its two real competing paratatikos forms ("φυσούσε", "φύσαγε") get classified by recognize_past_conjugation() into two different conjugation classes purely from each form's own ending shape (one modal-restricted, one not), and verb/__init__.py's paratatikos assembly -- unlike its aorist sibling, which already strips non-3rd-singular entries via `self.basic_forms[MODAL]` after the fact -- had no equivalent safety net, so which shape survived the merge depended on which competing form Python's hash-randomized set iteration happened to process first. Fixed by giving paratatikos the same post-hoc stripping aorist already had; verified deterministic for φυσάει/πονάει/ξεχνάει across 8 PYTHONHASHSEED values and 3 full-suite pytest runs per seed. Also fixed a stale `_version.py` (said 2.1.7, one release behind setup.cfg's 2.1.8) while bumping this release.

 * 2.1.8 (EEE) Fixed Noun(nom_pl, gender=MASC_PL).all() forcing genitive plural stress to the ultimate for EVERY masculine -ας/-ες pluralia-tantum noun given by its plural form with no known singular -- e.g. Noun('κανόνες', gender=MASC_PL) produced gen pl "κανονών" instead of the correct "κανόνων" (verified against Wiktionary and against the properly lemma-derived Noun('κανόνας').all(), which already got this right); same bug on Noun('πατέρες', gender=MASC_PL) -> "πατερών" instead of "πατέρων". Root cause: create_noun_decl.py's `nom_pl[-2:] in ['ες', 'ές', 'αι', 'αί']` branch (feeding a pluralia-tantum noun's own plural surface form, no real singular known) unconditionally forced ultimate stress, correct for feminine -α/-ες nouns of this same shape (ώρα/ώρες -> ωρών, still correct, unaffected) but wrong for masculine -ας/-ες ones, which are typically fixed-stress. The masc/fem distinction was available (the surrounding `for gender in genders:` loop variable) but unused for this decision -- now only forces ultimate when gender != MASC (or the input was already ultimate-accented). Found chasing eee-project's 2026-08-18 pluralia-tantum noun-checker fix, which had deliberately avoided guessing masc/fem genitive plural in GreekUtils specifically because this bug made the "obvious" fix (call Noun(plural, gender=MASC_PL) directly) produce a second wrong answer instead of the fabricated one it was replacing.

 * 2.1.7 (EEE) Fixed Noun('κεμπάπ').all() (and any other word only known via the aklita_gender lookup) raising a bare ValueError instead of returning its forms -- reported live from ellinika_b chapter_06's noun quiz as "must be ?" with no real answer shown. Root cause: create_noun_basic.py's `elif noun.lower() in aklita_gender.keys()` was a sibling of `if not gender:` rather than nested inside it (per git blame, an accidental regression -- the aklita_gender check predates the `if not gender:` wrapper added three days later around the other gender-guessing branches, which orphaned it), so it only fired when a caller already supplied a gender -- exactly the opposite of what a table meant to supply an *unknown* gender needs. Every real caller in the EEE stack (modern-greek-backend-eee's paradigm()) calls Noun(lemma).all() with neither gender nor aklito, so this table was silently unreachable for all of them. For κεμπάπ specifically, the pattern-guessing fallback produced an empty basic-forms dict, and merging_all_dictionaries's self-merge-empty-dict guard raised. Moved the elif inside the `if not gender:` chain and added 'κεμπάπ': NEUT to aklita_gender (it wasn't listed at all). Also moved this check to run *first* in the chain, ahead of the nouns_masc_fem/plur_tant_neut/-ικα heuristics: 5 of the 13 aklita_gender words (μάνατζερ, σεφ, ντετέκτιβ, ντεντέκτιβ, ρεπόρτερ) also sit in the much larger, corpus-derived 1263-word nouns_masc_fem set, which conflates genuinely dual-declining native common-gender nouns (δικαστής, βουλευτής, ...) with foreign job-title loanwords that are used with either article but never actually decline -- since nouns_masc_fem was checked first, it was shadowing aklita_gender for those 5 words even after the elif-nesting fix, producing the same incomplete masc+fem-split, empty-plural/genitive output as the original bug. aklita_gender is the deliberately curated, higher-confidence source (per its own docstring) so it now wins.
 * 2.1.6 (EEE) Fixed Pronoun('κάτι').all() returning 6 identical-value slots (masc/fem/neut x sg/pl, all "κάτι") instead of collapsing to its real single invariant form. κάτι the indefinite pronoun ("something") is documented άκλιτο (indeclinable) on Wiktionary -- same form in nom/acc/gen, no plural -- but create_pron_decl.py had it grouped with τι/ίντα/ήντα/είντα in the branch that repeats the word across every gender x number combination, rather than with καθετί/τίποτα/κατιτί/etc. in the branch that correctly returns just {SG: {NEUT: {NOM, ACC}}}. Moved κάτι to the latter branch. (Note: Wiktionary also lists an unrelated neuter *noun* κάτι, "a certain something/charisma", under a separate etymology, with its own το κάτι/τα κάτια declension -- that word is not this pronoun and its plural κάτια does not belong here.)
 * 2.1.5 (EEE) Fixed Adjective() silently mis-declining pronoun lemmas whose ending superficially resembles an adjective pattern -- e.g. κανένας hit the -ας/PENULTIMATE-accent branch and got a fabricated feminine "κανένα" and neuter "κανένικο" (neither real; Pronoun('κανένας').all() already declines it correctly as καμία/καμιά, κανένα). Added a guard rejecting the 22 PRONOUN_LEMMAS_GENDERED members whose Adjective-engine output empirically disagrees with Pronoun(lemma).all() (or has no comparable nominative-singular data at all), verified word-by-word across the full 44-word set -- deliberately narrower than PRONOUN_LEMMAS_GENDERED itself: ~20 words (ίδιος, μόνος, αυτός, τις, κάθε, ...) are genuinely dual-class, real adjectives AND real pronouns whose Adjective-engine output already agrees with Pronoun, and keep working through Adjective() unchanged. An earlier, broader version of this guard (reject anything in PRONOUN_LEMMAS) would have regressed those 20 words as a side effect; caught before release by comparing engine output for every member of the set instead of trusting the classification alone.
 * 2.1.4 (EEE) Fixed create_regular_perf_passive_root's CON2F_PASS branch (-ούμαι deponents like ισούμαι, δικαιούμαι, πληρούμαι, αξιούμαι, ...) using the wrong perfect-passive suffix (-ηθ- instead of -ωθ-) for 14 of the 19 verbs in this conjugation class -- verified against the real-text corpus that -ωθ- is the correct suffix for those 14, restored the corpus-checked fallback to -ηθ- for the one known exception (φιλοξενούμαι) that genuinely needs it, matching this file's existing fallback-chain pattern for every other conjugation class.
 * 2.1.3 (EEE) Fixed νόημα/πνεύμα/αίμα being misdetected as pluralia tantum by the noun+'ων' collision heuristic (νοήμων/πνεύμων/Αίμων are unrelated real words that happen to match the pattern) -- added a not_pluralia_tantum_ma exception list for this collision class.
 * 2.1.0 (EEE) Added PRONOUN_LEMMAS/PRONOUN_LEMMAS_GENDERED/PRONOUN_LEMMAS_PERSONAL/PRONOUN_LEMMAS_INDECLINABLE (resources/pronouns.py, re-exported at top level) -- the closed set of pronoun lemmas Pronoun.all() handles correctly, grouped by the shape of dict each returns. Built to let modern-greek-backend-eee wire up pos="pronoun"/"article" dispatch without duplicating this classification itself.
 * 2.0.8 Added stems allowing for free prefixing "uparx".
 * 2.0.7 Laika forms of nouns on -as constructed from nouns on -os will not display logia gen on -os
 * 2.0.6 Wider support for proper names on -ων, now it is assumed that if these are masculine, their declension is ων, ωνος, ωνα
 * 2.0.5 Improvements in handling of archaic attic declension on -ως
 * 2.0.4 Fixed bug that caused incorrect creation of gen pl for some indeclinable nouns.
 * 2.0.3 Fixed issue with augmentation of dimotic verbs prefixed with 'para'. Also forcibly removed katharevousan types from such verbs. Fixed issue with indeclinable nouns ending on 'a', for which previously erroneously gen pl with ων ending was being created.
 * 2.0.2 Fixed issue, when sigmatic aorist stem is created when it exists only for passive imperative (ζέστανα but ζεστάσου).
 * 2.0.1 Fixed inconsistencies in the format of the output (in pronouns, where in some cases forms were given as string and not as set of strings)
 * 2.0.0 Major code refactoring with changes that break previous API. Code is quicker by about 25%, better readability, new docs, before migrating, read usage docs.
 * 1.0.6 Minor fixes and dependency update
 * 1.0.5 A bug, that caused problems in aorist formation for compound verbs from βαίνω fixed.
 * 1.0.4 Added logic for multiple root formation in verbs on -άρω (σοκάρω, σοκαρίζω, σοκαρίσω), now the app will try to create also imperfect forms with a root on 'ιζ'. The Experiment with extending the core language check corpus failed miserably, as all the corpora I tried (even these from the EU) are unfortunately full of typos and orthographic errors, which, when used, introduced into the app huge problems. Next time I will try to use some NLTK magic and frequency lists to try them again.
 * 1.0.3 The problem with verbs with prefix para fixed by adding a flag to verb.create_all_forms para. If there is possibility, that there are two different verbs (like παραβλέπω/παραβλέψω and παραβλέπω/παραδώ), you have to set flag para to True. Fixed issue with non existent imper aor sg of compound verbs with βαίνω (like παρεμβαίνω).
 * 1.0.2 Updated list of irregular past passive participles, deleted most of them as they're not needed anymore and in places they would cause incorrect participle formation.
 * 1.0.1 Project is mature enough, some issue with dependency accentuation module fixed.
 * 0.9.4 Revised library of endings, added support for archaioprepes passive for verbs of type 'θέτω'.
 * 0.9.3 Added support for not very frequently used passive present imperative sg, added support for paratatikos for verbs on ώμαι.
 * 0.9.2 Update focused mainly on paratatikos, now it should deal better with lesser used conjugation types, mainly archaic. Also in passive paratatikos archaic endings 'to' and 'nto' are added to the verbs of basic conjugation types if they are found in corpus (like κυβερνείτο ή κυκλοφορείτο). Fixed issue with some modal verbs.
 * 0.9.1-alpha Substantial update mainly for code readability, but also many bugs fixed in the verb module.
 * 0.8.1  Big update. A lot of changes in verb module in most aspects. Creating perf roots should be more reliable, also added full support for archaic conjugation on ow (πληρώ, ζηλώ, ισούμαι). 
 * 0.7.3-beta Verbs are now forced to create passive paratatikos if there is passive present. 
 * 0.7.3-alpha Fixed bug which prevented participle to decline properly, added athematic participle for bainw.
 * 0.7.2   Fixed bugs that prevented some verbs from creating present passive forms, also verbs of type 'ίσταμαι' now provide all the possible forms together with pass aor participle (stas, stasa, stan).
 * 0.7.1-beta   Redesigned and much improved verb module. More accurate but also more eager to reproduce participles.
 * 0.6.15  Redesigned working with prefixes when creating basic verb forms.
 * 0.6.14  Modification in verb module, with special emphasis on syntheta from exw and agw, that sometimes were unrecognized correctly. Now fixed.
 * 0.6.13  Updated accentuation module, fixed issues with improper reduplication of pparticiples and some bug fixing in verb module.
 * 0.6.12  Updated grammar lists for correct accentuation of proparoxytona nouns on -os, fixed bug affecting one syllable forms of verbs.
 * 0.6.11  Better handling of archaic passive aorist, now creates it for more verbs with existing such a form.
 * 0.6.10  New conjugation type only for verbs of type kathistw, better handling, doesnt generate non existent inflected forms. 
 * 0.6.9   Improved handling of movable accent in some of adjective groups and of feminine -os adjectives.
 * 0.6.8   Minor review of pronoun module
 * 0.6.7   Minor bug fixing
 * 0.6.6   Minor bug fixing
 * 0.6.5   Improved handling of proper names, and reduplicated participles.
 * 0.6.4   Further improvements in the third declension, especially for nouns on -is
 * 0.6.3   Fixed minor issues, pluralia tantum now covered more extensively
 * 0.6.2   Fixed an issue with the lacking list of masc_fem nouns
 * 0.6.1   Extensively revised and fixed adjective and noun modules, now it covers multiple plural forms, also the app now deals better with accentuation of genitives, especially in feminine gender. Now uses extensive lists scraped from Wikileksiko for correct accentuation and for such issues as existence of genitives and the form of vocative ending in declension on -os.
 * 0.5.571 Quite a few fixes concerning mainly arxaioprepes types of adjective inflexions, 
 * 0.5.570 Fixed issues with aklita on i
 * 0.5.569 Fixed issues with adj on ous (arxaioprepes)
 * 0.5.568 Fixed issues with less regular adjective femina on a after consonants
 * 0.5.567 Fixes in proper_nouns on ous
 * 0.5.566 Small fixes to pronoun handling
 * 0.5.565 Changed wordlist (expanded), fixes in verb module (more liberal construction of aorist root) and in adjective module so that it can deal better with former participles used as adjectives now.
 * 0.5.555 Added irregular stem δεω and fixed declination of participles on ών
 * 0.5.554 Added irregular stem for gernw
 * 0.5.553 Fixes within irregular stems.
 * 0.5.552 Fixes for verbs on -υν and some irregularities (θάβω).
 * 0.5.550 Handling of elliptic verbs introduced, a list was used, other minor upgrades.
 * 0.5.546 Fixed issue with accentuation when there is possibility, that 'i' can be reproduced as consonant (teleiwnw)
 * 0.5.545 Fixed bug that prevented augmentation in past perf participles that begin on ψ ξ.
 * 0.5.544 Fixed bug with some derivatives of menw.
 * 0.5.543 Fixed bug with participles of pathainw, pethenw
 * 0.5.542 Improved recreating of sigmatic roots for passive imper.
 * 0.5.541 added prefixes in accentuation model. Small improvements in verb module.
 * 0.5.540 updated accentuation module.
 * 0.5.539 Added prefix antikata, improved inflexion on w, ois, oi
 * 0.5.537 Improved handling for isthmi
 * 0.5.535 If cannot create past pass part from pass root, try do it from act root (sthnw).
 * 0.5.533 Added irregular passive roots (klept-klap, fer-ferth)
 * 0.5.532 Improved handling of verbs on aro (aor iso), also ago is created correctly.
 * 0.5.530 Added handling for loan verbs on aro to add a common perf root on risw.
 * 0.5.527 Added logic to create imperative forms on ete for roots on r, n, if there is no form with te.
 * 0.5.526 Fixed bug when logic for t/th alternation was applied to different verbs
 * 0.5.525 Some addition to irregular roots
 * 0.5.521 Fixed bug with aorist on hn, where basic form was given with hn not h.
 * 0.5.520 Labainw and lambanw fixed.
 * 0.5.519 Again bugs with thita/tau in deponens, fixed for now.
 * 0.5.518 improved handling of thita to tau mutual existence in pass roots. 
 * 0.5.517 fixed bazw, it has passive in historical times.
 * 0.5.516 added irregular root pair ftheir fthar
 * 0.5.515 added double handling for passive perfect roots that and with t, but can sometimes endwith th. Added pass perf particple handling for roots that end on gx.
 * 0.5.511 Fixed issue with passive future wrong con recognition, improved handling of augmentation of passive perf. part.
 * 0.5.500 Fixed issue with augmented prefixes where a changes to h.
 * 0.5.499 Fixed issue with participles and passive aorist in verbs that consist of exw and agw.
 * 0.5.490 Added masc exceptions for us, os, and better handling of fem on is ews.
 * 0.5.485 Fixed bug with aorist forms of deponens when multiple roots
 * 0.5.475 Fixing issue with augmented prefixes (in modern-greek-accentuation library)
 * 0.5.460 Minor improvements to code readability.
 * 0.5.450 Bugs in verbs, imperatives for longer verbs in con2b concjuntive, clash paw and pw, solved.
 * 0.5.425 Improved handling of passive perfect participles, when there are more than one.
 * 0.5.405 Fixed issues with monotonic constraints on pronouns and adverbs, removed gen pl from adj on hs, iko
 * 0.5.40 Fixed inner augmentation (eggrafo, syllambano)
 * 0.5.33 Fixed handling of 2 syllables on ao (spao) and improved augment handling.
 * 0.5.32 Fixed handling of a irregularities in pao verb.
 * 0.5.31 Fixed issue with missing acc in us/hs eis noun inflexion type.
 * 0.5.3 Fixed issue with incorrect inflexion of nouns on 'hs/us and eis'.
 * 0.5.2 Fixed bug with accentuation of composita like katexo and paraeimai.
 * 0.5.1 Updated accentuation module, fixed bug with eimai, fixed bug with aorist participles.
 * 0.5.0 Updated accentuation module, that deals better with augmentation of verbs.
 * 0.4.9 Improved accentuation handling, improved handling of sg only nouns.
 * 0.4.8 Added optional flag aklito for nouns and adjectives (boolean).
 * 0.4.7 Bug fixes, added: adj on wr, verbs (aor and parat) on arw
 * 0.4.6 Bug with single syllable verbs fixed
 * 0.4.5 Small improvements, fixing bug with endings eimai, added adv pron and smaller improvements
 * 0.4.0 Code refactored, changed import paths, fixing bug causing problems with imports
 * 0.3.0 Fixed bug when a possible prefix of a verb is identical with a verb itself, minor refactoring of the code
 * 0.2.6 Fixed handling of indeclinable nouns (those on r, n etc were ignored)
 * 0.2.5 Added surname handling
 * 0.2.4 Minor fixes, updated requirements, updated word lists
 * 0.2.3 Added a more comprehensive corpus of the Greek words utilizing wikileksiko corpus, small improvements to the handling of prefixes in verbs
 * 0.2.2 Fixed exceptions message
 * 0.2.1 Fixes in verb module, mainly to modal verbs but also some minor issues resolved also. Added custom exceptions in exceptions module

 * 0.1.15 Added handling for ancient adjectives from 3rd declination (is, itos, ks, kos), and also for attic declination
 * 0.1.14 Added logic for contracted ancient adjectives on ous, oun, some minor improvements
 * 0.1.13 Added logic for resolving inflexion type of adjective that cannot be helped by corpus
 * 0.1.12 Fixed issue with adj on hs with feminine on issa, and error which occurred if an adj doesnt have an adverb
 * 0.1.11 Fixed bug in adjectives, where not existent superlative would lead to a crash
 * 0.1.10 Fixes to numerals, now doesn't return alternative forms
 * 0.1.9 Refactored numerals, minor fixes in noun and adj
 * 0.1.8 Minor fixes in noun, now works better with additional info on gender and inflection.
 * 0.1.6 Fixed issue with path to pickled db, db included in package
 * 0.1.4 Fixed issue with dependencies, fixed path to greek_corpus db.
 * 0.1.3 Added es, ous neutral nouns, fixed issue with hs, eis nouns, added new pronoun paradigms, added flag 'aklito' for nouns and adjectives.
 * 0.1.2 Fixed issue with double vocatives in some two syllable proper masculine names
 * 0.1.1 Initial release

