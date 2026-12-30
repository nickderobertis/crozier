

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftMorphologyAttrValueItem(enum.StrEnum):
    OTHER = "OTHER"
    ATTR_ANIMACY = "ATTR_ANIMACY"
    UNSP_ANIMACY = "UNSP_ANIMACY"
    ANIMATE = "ANIMATE"
    INANIMATE = "INANIMATE"
    IRRATIONAL = "IRRATIONAL"
    RATIONAL = "RATIONAL"
    PERSONAL = "PERSONAL"
    ATTR_ASPECT = "ATTR_ASPECT"
    UNSP_ASPECT = "UNSP_ASPECT"
    PERFECT = "PERFECT"
    IMPERFECT = "IMPERFECT"
    PROGRESSIVE = "PROGRESSIVE"
    ATTR_CASE = "ATTR_CASE"
    UNSP_CASE = "UNSP_CASE"
    NOMINATIVE = "NOMINATIVE"
    ACCUSATIVE = "ACCUSATIVE"
    DATIVE = "DATIVE"
    GENITIVE = "GENITIVE"
    PREPOSITIONAL = "PREPOSITIONAL"
    INSTRUMENTAL = "INSTRUMENTAL"
    VOCATIVE = "VOCATIVE"
    ADVERBIAL = "ADVERBIAL"
    COMPLEMENTIVE = "COMPLEMENTIVE"
    LOCATIVE = "LOCATIVE"
    OBLIQUE = "OBLIQUE"
    PARTITIVE = "PARTITIVE"
    REFLEXIVE_CASE = "REFLEXIVE_CASE"
    RELATIVE_CASE = "RELATIVE_CASE"
    DIRECT_CASE = "DIRECT_CASE"
    ERGATIVE = "ERGATIVE"
    ATTR_DEFINITENESS = "ATTR_DEFINITENESS"
    UNSP_DEFINITENESS = "UNSP_DEFINITENESS"
    DEFINITE = "DEFINITE"
    INDEFINITE = "INDEFINITE"
    ATTR_DEGREE = "ATTR_DEGREE"
    UNSP_DEGREE = "UNSP_DEGREE"
    COMPARATIVE = "COMPARATIVE"
    SUPERLATIVE = "SUPERLATIVE"
    POSITIVE = "POSITIVE"
    ABSOLUTE_DEGREE = "ABSOLUTE_DEGREE"
    RELATIVE_DEGREE = "RELATIVE_DEGREE"
    ATTR_FORM = "ATTR_FORM"
    UNSP_FORM = "UNSP_FORM"
    ADNOMIAL = "ADNOMIAL"
    AUXILIARY = "AUXILIARY"
    COMPLEMENTIZER = "COMPLEMENTIZER"
    FINAL_ENDING = "FINAL_ENDING"
    GERUND = "GERUND"
    IRREALIS = "IRREALIS"
    LONG_FORM = "LONG_FORM"
    ORDER_FORM = "ORDER_FORM"
    REALIS = "REALIS"
    SHORT_FORM = "SHORT_FORM"
    SPECIFIC_FORM = "SPECIFIC_FORM"
    ATTR_GENDER_AGR = "ATTR_GENDER_AGR"
    UNSP_GENDER_AGR = "UNSP_GENDER_AGR"
    FEMININE_AGR = "FEMININE_AGR"
    MASCULINE_AGR = "MASCULINE_AGR"
    NEUTER_AGR = "NEUTER_AGR"
    ATTR_GENDER = "ATTR_GENDER"
    UNSP_GENDER = "UNSP_GENDER"
    FEMININE = "FEMININE"
    MASCULINE = "MASCULINE"
    NEUTER = "NEUTER"
    PLURALE_TANTUM = "PLURALE_TANTUM"
    COMMON = "COMMON"
    ATTR_MOOD = "ATTR_MOOD"
    UNSP_MOOD = "UNSP_MOOD"
    CONDITIONAL_MOOD = "CONDITIONAL_MOOD"
    IMPERATIVE = "IMPERATIVE"
    INDICATIVE = "INDICATIVE"
    INTERROGATIVE = "INTERROGATIVE"
    JUSSIVE = "JUSSIVE"
    SUBJUNCTIVE = "SUBJUNCTIVE"
    SUBJUNCTIVE1 = "SUBJUNCTIVE1"
    SUBJUNCTIVE2 = "SUBJUNCTIVE2"
    OPTATIVE = "OPTATIVE"
    ATTR_NUMBER_AGR = "ATTR_NUMBER_AGR"
    UNSP_NUMBER_AGR = "UNSP_NUMBER_AGR"
    SINGULAR_AGR = "SINGULAR_AGR"
    PLURAL_AGR = "PLURAL_AGR"
    ATTR_NUMBER = "ATTR_NUMBER"
    UNSP_NUMBER = "UNSP_NUMBER"
    SINGULAR = "SINGULAR"
    PLURAL = "PLURAL"
    DUAL = "DUAL"
    ATTR_PERSON = "ATTR_PERSON"
    UNSP_PERSON = "UNSP_PERSON"
    FIRST = "FIRST"
    SECOND = "SECOND"
    THIRD = "THIRD"
    REFLEXIVE_PERSON = "REFLEXIVE_PERSON"
    ATTR_PROPER = "ATTR_PROPER"
    UNSP_PROPER = "UNSP_PROPER"
    NOT_PROPER = "NOT_PROPER"
    PROPER = "PROPER"
    ATTR_RECIPROCITY = "ATTR_RECIPROCITY"
    UNSP_RECIPROCITY = "UNSP_RECIPROCITY"
    NON_RECIPROCAL = "NON_RECIPROCAL"
    RECIPROCAL = "RECIPROCAL"
    ATTR_TENSE = "ATTR_TENSE"
    UNSP_TENSE = "UNSP_TENSE"
    CONDITIONAL_TENSE = "CONDITIONAL_TENSE"
    FUTURE = "FUTURE"
    PAST = "PAST"
    PRESENT = "PRESENT"
    PLUPERFECT = "PLUPERFECT"
    IMPERFECT_TENSE = "IMPERFECT_TENSE"
    ATTR_VOICE = "ATTR_VOICE"
    UNSP_VOICE = "UNSP_VOICE"
    ACTIVE = "ACTIVE"
    CAUSATIVE = "CAUSATIVE"
    PASSIVE = "PASSIVE"
    ATTR_GENDER_ANTECEDENT = "ATTR_GENDER_ANTECEDENT"
    UNSP_GENDER_ANTECEDENT = "UNSP_GENDER_ANTECEDENT"
    FEMININE_ANTECEDENT = "FEMININE_ANTECEDENT"
    MASCULINE_ANTECEDENT = "MASCULINE_ANTECEDENT"
    NEUTER_ANTECEDENT = "NEUTER_ANTECEDENT"
    ATTR_NUMBER_ANTECEDENT = "ATTR_NUMBER_ANTECEDENT"
    UNSP_NUMBER_ANTECEDENT = "UNSP_NUMBER_ANTECEDENT"
    SINGULAR_ANTECEDENT = "SINGULAR_ANTECEDENT"
    PLURAL_ANTECEDENT = "PLURAL_ANTECEDENT"
    ATTR_HONORIFIC = "ATTR_HONORIFIC"
    UNSP_HONORIFIC = "UNSP_HONORIFIC"
    HONORIFIC = "HONORIFIC"
    ATTR_FORMALITY = "ATTR_FORMALITY"
    UNSP_FORMALITY = "UNSP_FORMALITY"
    FORMAL = "FORMAL"
    INFORMAL = "INFORMAL"
    ATTR_INFLECTION_TYPE = "ATTR_INFLECTION_TYPE"
    UNSP_INFLECTION_TYPE = "UNSP_INFLECTION_TYPE"
    WEAK_INFLECTION = "WEAK_INFLECTION"
    STRONG_INFLECTION = "STRONG_INFLECTION"
    MIXED_INFLECTION = "MIXED_INFLECTION"

    def visit(
        self,
        other: typing.Callable[[], T_Result],
        attr_animacy: typing.Callable[[], T_Result],
        unsp_animacy: typing.Callable[[], T_Result],
        animate: typing.Callable[[], T_Result],
        inanimate: typing.Callable[[], T_Result],
        irrational: typing.Callable[[], T_Result],
        rational: typing.Callable[[], T_Result],
        personal: typing.Callable[[], T_Result],
        attr_aspect: typing.Callable[[], T_Result],
        unsp_aspect: typing.Callable[[], T_Result],
        perfect: typing.Callable[[], T_Result],
        imperfect: typing.Callable[[], T_Result],
        progressive: typing.Callable[[], T_Result],
        attr_case: typing.Callable[[], T_Result],
        unsp_case: typing.Callable[[], T_Result],
        nominative: typing.Callable[[], T_Result],
        accusative: typing.Callable[[], T_Result],
        dative: typing.Callable[[], T_Result],
        genitive: typing.Callable[[], T_Result],
        prepositional: typing.Callable[[], T_Result],
        instrumental: typing.Callable[[], T_Result],
        vocative: typing.Callable[[], T_Result],
        adverbial: typing.Callable[[], T_Result],
        complementive: typing.Callable[[], T_Result],
        locative: typing.Callable[[], T_Result],
        oblique: typing.Callable[[], T_Result],
        partitive: typing.Callable[[], T_Result],
        reflexive_case: typing.Callable[[], T_Result],
        relative_case: typing.Callable[[], T_Result],
        direct_case: typing.Callable[[], T_Result],
        ergative: typing.Callable[[], T_Result],
        attr_definiteness: typing.Callable[[], T_Result],
        unsp_definiteness: typing.Callable[[], T_Result],
        definite: typing.Callable[[], T_Result],
        indefinite: typing.Callable[[], T_Result],
        attr_degree: typing.Callable[[], T_Result],
        unsp_degree: typing.Callable[[], T_Result],
        comparative: typing.Callable[[], T_Result],
        superlative: typing.Callable[[], T_Result],
        positive: typing.Callable[[], T_Result],
        absolute_degree: typing.Callable[[], T_Result],
        relative_degree: typing.Callable[[], T_Result],
        attr_form: typing.Callable[[], T_Result],
        unsp_form: typing.Callable[[], T_Result],
        adnomial: typing.Callable[[], T_Result],
        auxiliary: typing.Callable[[], T_Result],
        complementizer: typing.Callable[[], T_Result],
        final_ending: typing.Callable[[], T_Result],
        gerund: typing.Callable[[], T_Result],
        irrealis: typing.Callable[[], T_Result],
        long_form: typing.Callable[[], T_Result],
        order_form: typing.Callable[[], T_Result],
        realis: typing.Callable[[], T_Result],
        short_form: typing.Callable[[], T_Result],
        specific_form: typing.Callable[[], T_Result],
        attr_gender_agr: typing.Callable[[], T_Result],
        unsp_gender_agr: typing.Callable[[], T_Result],
        feminine_agr: typing.Callable[[], T_Result],
        masculine_agr: typing.Callable[[], T_Result],
        neuter_agr: typing.Callable[[], T_Result],
        attr_gender: typing.Callable[[], T_Result],
        unsp_gender: typing.Callable[[], T_Result],
        feminine: typing.Callable[[], T_Result],
        masculine: typing.Callable[[], T_Result],
        neuter: typing.Callable[[], T_Result],
        plurale_tantum: typing.Callable[[], T_Result],
        common: typing.Callable[[], T_Result],
        attr_mood: typing.Callable[[], T_Result],
        unsp_mood: typing.Callable[[], T_Result],
        conditional_mood: typing.Callable[[], T_Result],
        imperative: typing.Callable[[], T_Result],
        indicative: typing.Callable[[], T_Result],
        interrogative: typing.Callable[[], T_Result],
        jussive: typing.Callable[[], T_Result],
        subjunctive: typing.Callable[[], T_Result],
        subjunctive1: typing.Callable[[], T_Result],
        subjunctive2: typing.Callable[[], T_Result],
        optative: typing.Callable[[], T_Result],
        attr_number_agr: typing.Callable[[], T_Result],
        unsp_number_agr: typing.Callable[[], T_Result],
        singular_agr: typing.Callable[[], T_Result],
        plural_agr: typing.Callable[[], T_Result],
        attr_number: typing.Callable[[], T_Result],
        unsp_number: typing.Callable[[], T_Result],
        singular: typing.Callable[[], T_Result],
        plural: typing.Callable[[], T_Result],
        dual: typing.Callable[[], T_Result],
        attr_person: typing.Callable[[], T_Result],
        unsp_person: typing.Callable[[], T_Result],
        first: typing.Callable[[], T_Result],
        second: typing.Callable[[], T_Result],
        third: typing.Callable[[], T_Result],
        reflexive_person: typing.Callable[[], T_Result],
        attr_proper: typing.Callable[[], T_Result],
        unsp_proper: typing.Callable[[], T_Result],
        not_proper: typing.Callable[[], T_Result],
        proper: typing.Callable[[], T_Result],
        attr_reciprocity: typing.Callable[[], T_Result],
        unsp_reciprocity: typing.Callable[[], T_Result],
        non_reciprocal: typing.Callable[[], T_Result],
        reciprocal: typing.Callable[[], T_Result],
        attr_tense: typing.Callable[[], T_Result],
        unsp_tense: typing.Callable[[], T_Result],
        conditional_tense: typing.Callable[[], T_Result],
        future: typing.Callable[[], T_Result],
        past: typing.Callable[[], T_Result],
        present: typing.Callable[[], T_Result],
        pluperfect: typing.Callable[[], T_Result],
        imperfect_tense: typing.Callable[[], T_Result],
        attr_voice: typing.Callable[[], T_Result],
        unsp_voice: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        causative: typing.Callable[[], T_Result],
        passive: typing.Callable[[], T_Result],
        attr_gender_antecedent: typing.Callable[[], T_Result],
        unsp_gender_antecedent: typing.Callable[[], T_Result],
        feminine_antecedent: typing.Callable[[], T_Result],
        masculine_antecedent: typing.Callable[[], T_Result],
        neuter_antecedent: typing.Callable[[], T_Result],
        attr_number_antecedent: typing.Callable[[], T_Result],
        unsp_number_antecedent: typing.Callable[[], T_Result],
        singular_antecedent: typing.Callable[[], T_Result],
        plural_antecedent: typing.Callable[[], T_Result],
        attr_honorific: typing.Callable[[], T_Result],
        unsp_honorific: typing.Callable[[], T_Result],
        honorific: typing.Callable[[], T_Result],
        attr_formality: typing.Callable[[], T_Result],
        unsp_formality: typing.Callable[[], T_Result],
        formal: typing.Callable[[], T_Result],
        informal: typing.Callable[[], T_Result],
        attr_inflection_type: typing.Callable[[], T_Result],
        unsp_inflection_type: typing.Callable[[], T_Result],
        weak_inflection: typing.Callable[[], T_Result],
        strong_inflection: typing.Callable[[], T_Result],
        mixed_inflection: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSaftMorphologyAttrValueItem.OTHER:
            return other()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_ANIMACY:
            return attr_animacy()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_ANIMACY:
            return unsp_animacy()
        if self is NlpSaftMorphologyAttrValueItem.ANIMATE:
            return animate()
        if self is NlpSaftMorphologyAttrValueItem.INANIMATE:
            return inanimate()
        if self is NlpSaftMorphologyAttrValueItem.IRRATIONAL:
            return irrational()
        if self is NlpSaftMorphologyAttrValueItem.RATIONAL:
            return rational()
        if self is NlpSaftMorphologyAttrValueItem.PERSONAL:
            return personal()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_ASPECT:
            return attr_aspect()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_ASPECT:
            return unsp_aspect()
        if self is NlpSaftMorphologyAttrValueItem.PERFECT:
            return perfect()
        if self is NlpSaftMorphologyAttrValueItem.IMPERFECT:
            return imperfect()
        if self is NlpSaftMorphologyAttrValueItem.PROGRESSIVE:
            return progressive()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_CASE:
            return attr_case()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_CASE:
            return unsp_case()
        if self is NlpSaftMorphologyAttrValueItem.NOMINATIVE:
            return nominative()
        if self is NlpSaftMorphologyAttrValueItem.ACCUSATIVE:
            return accusative()
        if self is NlpSaftMorphologyAttrValueItem.DATIVE:
            return dative()
        if self is NlpSaftMorphologyAttrValueItem.GENITIVE:
            return genitive()
        if self is NlpSaftMorphologyAttrValueItem.PREPOSITIONAL:
            return prepositional()
        if self is NlpSaftMorphologyAttrValueItem.INSTRUMENTAL:
            return instrumental()
        if self is NlpSaftMorphologyAttrValueItem.VOCATIVE:
            return vocative()
        if self is NlpSaftMorphologyAttrValueItem.ADVERBIAL:
            return adverbial()
        if self is NlpSaftMorphologyAttrValueItem.COMPLEMENTIVE:
            return complementive()
        if self is NlpSaftMorphologyAttrValueItem.LOCATIVE:
            return locative()
        if self is NlpSaftMorphologyAttrValueItem.OBLIQUE:
            return oblique()
        if self is NlpSaftMorphologyAttrValueItem.PARTITIVE:
            return partitive()
        if self is NlpSaftMorphologyAttrValueItem.REFLEXIVE_CASE:
            return reflexive_case()
        if self is NlpSaftMorphologyAttrValueItem.RELATIVE_CASE:
            return relative_case()
        if self is NlpSaftMorphologyAttrValueItem.DIRECT_CASE:
            return direct_case()
        if self is NlpSaftMorphologyAttrValueItem.ERGATIVE:
            return ergative()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_DEFINITENESS:
            return attr_definiteness()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_DEFINITENESS:
            return unsp_definiteness()
        if self is NlpSaftMorphologyAttrValueItem.DEFINITE:
            return definite()
        if self is NlpSaftMorphologyAttrValueItem.INDEFINITE:
            return indefinite()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_DEGREE:
            return attr_degree()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_DEGREE:
            return unsp_degree()
        if self is NlpSaftMorphologyAttrValueItem.COMPARATIVE:
            return comparative()
        if self is NlpSaftMorphologyAttrValueItem.SUPERLATIVE:
            return superlative()
        if self is NlpSaftMorphologyAttrValueItem.POSITIVE:
            return positive()
        if self is NlpSaftMorphologyAttrValueItem.ABSOLUTE_DEGREE:
            return absolute_degree()
        if self is NlpSaftMorphologyAttrValueItem.RELATIVE_DEGREE:
            return relative_degree()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_FORM:
            return attr_form()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_FORM:
            return unsp_form()
        if self is NlpSaftMorphologyAttrValueItem.ADNOMIAL:
            return adnomial()
        if self is NlpSaftMorphologyAttrValueItem.AUXILIARY:
            return auxiliary()
        if self is NlpSaftMorphologyAttrValueItem.COMPLEMENTIZER:
            return complementizer()
        if self is NlpSaftMorphologyAttrValueItem.FINAL_ENDING:
            return final_ending()
        if self is NlpSaftMorphologyAttrValueItem.GERUND:
            return gerund()
        if self is NlpSaftMorphologyAttrValueItem.IRREALIS:
            return irrealis()
        if self is NlpSaftMorphologyAttrValueItem.LONG_FORM:
            return long_form()
        if self is NlpSaftMorphologyAttrValueItem.ORDER_FORM:
            return order_form()
        if self is NlpSaftMorphologyAttrValueItem.REALIS:
            return realis()
        if self is NlpSaftMorphologyAttrValueItem.SHORT_FORM:
            return short_form()
        if self is NlpSaftMorphologyAttrValueItem.SPECIFIC_FORM:
            return specific_form()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_GENDER_AGR:
            return attr_gender_agr()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_GENDER_AGR:
            return unsp_gender_agr()
        if self is NlpSaftMorphologyAttrValueItem.FEMININE_AGR:
            return feminine_agr()
        if self is NlpSaftMorphologyAttrValueItem.MASCULINE_AGR:
            return masculine_agr()
        if self is NlpSaftMorphologyAttrValueItem.NEUTER_AGR:
            return neuter_agr()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_GENDER:
            return attr_gender()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_GENDER:
            return unsp_gender()
        if self is NlpSaftMorphologyAttrValueItem.FEMININE:
            return feminine()
        if self is NlpSaftMorphologyAttrValueItem.MASCULINE:
            return masculine()
        if self is NlpSaftMorphologyAttrValueItem.NEUTER:
            return neuter()
        if self is NlpSaftMorphologyAttrValueItem.PLURALE_TANTUM:
            return plurale_tantum()
        if self is NlpSaftMorphologyAttrValueItem.COMMON:
            return common()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_MOOD:
            return attr_mood()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_MOOD:
            return unsp_mood()
        if self is NlpSaftMorphologyAttrValueItem.CONDITIONAL_MOOD:
            return conditional_mood()
        if self is NlpSaftMorphologyAttrValueItem.IMPERATIVE:
            return imperative()
        if self is NlpSaftMorphologyAttrValueItem.INDICATIVE:
            return indicative()
        if self is NlpSaftMorphologyAttrValueItem.INTERROGATIVE:
            return interrogative()
        if self is NlpSaftMorphologyAttrValueItem.JUSSIVE:
            return jussive()
        if self is NlpSaftMorphologyAttrValueItem.SUBJUNCTIVE:
            return subjunctive()
        if self is NlpSaftMorphologyAttrValueItem.SUBJUNCTIVE1:
            return subjunctive1()
        if self is NlpSaftMorphologyAttrValueItem.SUBJUNCTIVE2:
            return subjunctive2()
        if self is NlpSaftMorphologyAttrValueItem.OPTATIVE:
            return optative()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_NUMBER_AGR:
            return attr_number_agr()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_NUMBER_AGR:
            return unsp_number_agr()
        if self is NlpSaftMorphologyAttrValueItem.SINGULAR_AGR:
            return singular_agr()
        if self is NlpSaftMorphologyAttrValueItem.PLURAL_AGR:
            return plural_agr()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_NUMBER:
            return attr_number()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_NUMBER:
            return unsp_number()
        if self is NlpSaftMorphologyAttrValueItem.SINGULAR:
            return singular()
        if self is NlpSaftMorphologyAttrValueItem.PLURAL:
            return plural()
        if self is NlpSaftMorphologyAttrValueItem.DUAL:
            return dual()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_PERSON:
            return attr_person()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_PERSON:
            return unsp_person()
        if self is NlpSaftMorphologyAttrValueItem.FIRST:
            return first()
        if self is NlpSaftMorphologyAttrValueItem.SECOND:
            return second()
        if self is NlpSaftMorphologyAttrValueItem.THIRD:
            return third()
        if self is NlpSaftMorphologyAttrValueItem.REFLEXIVE_PERSON:
            return reflexive_person()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_PROPER:
            return attr_proper()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_PROPER:
            return unsp_proper()
        if self is NlpSaftMorphologyAttrValueItem.NOT_PROPER:
            return not_proper()
        if self is NlpSaftMorphologyAttrValueItem.PROPER:
            return proper()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_RECIPROCITY:
            return attr_reciprocity()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_RECIPROCITY:
            return unsp_reciprocity()
        if self is NlpSaftMorphologyAttrValueItem.NON_RECIPROCAL:
            return non_reciprocal()
        if self is NlpSaftMorphologyAttrValueItem.RECIPROCAL:
            return reciprocal()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_TENSE:
            return attr_tense()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_TENSE:
            return unsp_tense()
        if self is NlpSaftMorphologyAttrValueItem.CONDITIONAL_TENSE:
            return conditional_tense()
        if self is NlpSaftMorphologyAttrValueItem.FUTURE:
            return future()
        if self is NlpSaftMorphologyAttrValueItem.PAST:
            return past()
        if self is NlpSaftMorphologyAttrValueItem.PRESENT:
            return present()
        if self is NlpSaftMorphologyAttrValueItem.PLUPERFECT:
            return pluperfect()
        if self is NlpSaftMorphologyAttrValueItem.IMPERFECT_TENSE:
            return imperfect_tense()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_VOICE:
            return attr_voice()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_VOICE:
            return unsp_voice()
        if self is NlpSaftMorphologyAttrValueItem.ACTIVE:
            return active()
        if self is NlpSaftMorphologyAttrValueItem.CAUSATIVE:
            return causative()
        if self is NlpSaftMorphologyAttrValueItem.PASSIVE:
            return passive()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_GENDER_ANTECEDENT:
            return attr_gender_antecedent()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_GENDER_ANTECEDENT:
            return unsp_gender_antecedent()
        if self is NlpSaftMorphologyAttrValueItem.FEMININE_ANTECEDENT:
            return feminine_antecedent()
        if self is NlpSaftMorphologyAttrValueItem.MASCULINE_ANTECEDENT:
            return masculine_antecedent()
        if self is NlpSaftMorphologyAttrValueItem.NEUTER_ANTECEDENT:
            return neuter_antecedent()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_NUMBER_ANTECEDENT:
            return attr_number_antecedent()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_NUMBER_ANTECEDENT:
            return unsp_number_antecedent()
        if self is NlpSaftMorphologyAttrValueItem.SINGULAR_ANTECEDENT:
            return singular_antecedent()
        if self is NlpSaftMorphologyAttrValueItem.PLURAL_ANTECEDENT:
            return plural_antecedent()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_HONORIFIC:
            return attr_honorific()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_HONORIFIC:
            return unsp_honorific()
        if self is NlpSaftMorphologyAttrValueItem.HONORIFIC:
            return honorific()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_FORMALITY:
            return attr_formality()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_FORMALITY:
            return unsp_formality()
        if self is NlpSaftMorphologyAttrValueItem.FORMAL:
            return formal()
        if self is NlpSaftMorphologyAttrValueItem.INFORMAL:
            return informal()
        if self is NlpSaftMorphologyAttrValueItem.ATTR_INFLECTION_TYPE:
            return attr_inflection_type()
        if self is NlpSaftMorphologyAttrValueItem.UNSP_INFLECTION_TYPE:
            return unsp_inflection_type()
        if self is NlpSaftMorphologyAttrValueItem.WEAK_INFLECTION:
            return weak_inflection()
        if self is NlpSaftMorphologyAttrValueItem.STRONG_INFLECTION:
            return strong_inflection()
        if self is NlpSaftMorphologyAttrValueItem.MIXED_INFLECTION:
            return mixed_inflection()
