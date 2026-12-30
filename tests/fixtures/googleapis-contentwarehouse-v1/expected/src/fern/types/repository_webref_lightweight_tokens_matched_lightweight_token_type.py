

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefLightweightTokensMatchedLightweightTokenType(enum.StrEnum):
    """
    The type of the lightweight token match, which provides the semantic information.
    """

    UNKNOWN = "UNKNOWN"
    DEFINITE = "DEFINITE"
    INDEFINITE = "INDEFINITE"
    FEMININE_DETERMINER = "FEMININE_DETERMINER"
    FEMININE_ADJECTIVE = "FEMININE_ADJECTIVE"
    ABLATIVE = "ABLATIVE"
    ADESSIVE = "ADESSIVE"
    ALLATIVE = "ALLATIVE"
    LOCATIVE = "LOCATIVE"
    ACROSS_FROM = "ACROSS_FROM"
    BEHIND = "BEHIND"
    IN_FRONT = "IN_FRONT"
    EAST = "EAST"
    WEST = "WEST"
    NORTH = "NORTH"
    SOUTH = "SOUTH"
    LEFT = "LEFT"
    RIGHT = "RIGHT"
    ADJACENT = "ADJACENT"
    GENITIVE = "GENITIVE"
    ACCUSATIVE = "ACCUSATIVE"
    INSTRUMENTAL = "INSTRUMENTAL"
    DATIVE = "DATIVE"
    CAUSATIVE = "CAUSATIVE"
    SOCIATIVE = "SOCIATIVE"
    INTERROGATIVE = "INTERROGATIVE"
    PREPOSITIONAL = "PREPOSITIONAL"
    VOCATIVE = "VOCATIVE"
    OBLIQUE = "OBLIQUE"
    EMPHATIC = "EMPHATIC"
    MESSAGE_RECIPIENT = "MESSAGE_RECIPIENT"
    MESSAGE_INITIATOR = "MESSAGE_INITIATOR"
    MY_POSSESSION = "MY_POSSESSION"
    OUR_POSSESSION = "OUR_POSSESSION"
    YOUR_SINGULAR_POSSESSION = "YOUR_SINGULAR_POSSESSION"
    YOUR_PLURAL_POSSESSION = "YOUR_PLURAL_POSSESSION"
    YOUR_POLITE_POSSESSION = "YOUR_POLITE_POSSESSION"
    TRANSLATE_SOURCE_LANGUAGE = "TRANSLATE_SOURCE_LANGUAGE"
    TRANSLATE_TARGET_LANGUAGE = "TRANSLATE_TARGET_LANGUAGE"
    NEW_MODIFIER = "NEW_MODIFIER"
    RECENT_MODIFIER = "RECENT_MODIFIER"
    COURTESY_WORD = "COURTESY_WORD"
    GENERIC_ADPOSITION = "GENERIC_ADPOSITION"
    TARGET_CURRENCY = "TARGET_CURRENCY"
    SOURCE_CURRENCY = "SOURCE_CURRENCY"
    PLURAL = "PLURAL"
    CONJUNCTIVE = "CONJUNCTIVE"
    OPPOSITION_CONJUNCTIVE = "OPPOSITION_CONJUNCTIVE"
    MASCULINE_HONORIFIC = "MASCULINE_HONORIFIC"
    FEMININE_HONORIFIC = "FEMININE_HONORIFIC"
    GENERIC_HONORIFIC = "GENERIC_HONORIFIC"
    NEGATIVE_SUPERLATIVE = "NEGATIVE_SUPERLATIVE"
    SUPERLATIVE = "SUPERLATIVE"
    FACET_AUDIENCE = "FACET_AUDIENCE"
    FACET_PURPOSE = "FACET_PURPOSE"
    FACET_EXCLUSION = "FACET_EXCLUSION"
    FACET_SETTING_BY_LOCATION = "FACET_SETTING_BY_LOCATION"
    FACET_DECORATIVE_PATTERN = "FACET_DECORATIVE_PATTERN"
    FACET_ELECTRONIC_DEVICE_CONNECTIVITY = "FACET_ELECTRONIC_DEVICE_CONNECTIVITY"
    FACET_DIETARY_RESTRICTION = "FACET_DIETARY_RESTRICTION"
    FACET_ACTOR = "FACET_ACTOR"
    FACET_ADAPTATION_SOURCE = "FACET_ADAPTATION_SOURCE"
    FACET_AGE = "FACET_AGE"
    FACET_AUTHOR = "FACET_AUTHOR"
    FACET_AUTHOR_OF_ADAPTATION_SOURCE = "FACET_AUTHOR_OF_ADAPTATION_SOURCE"
    FACET_AWARD_NOMINATED_FOR = "FACET_AWARD_NOMINATED_FOR"
    FACET_AWARD_WON = "FACET_AWARD_WON"
    FACET_BATTERY_LIFE = "FACET_BATTERY_LIFE"
    FACET_BATTERY_TYPE = "FACET_BATTERY_TYPE"
    FACET_BRAND = "FACET_BRAND"
    FACET_COLOR = "FACET_COLOR"
    FACET_COUNTRY_OF_ORIGIN = "FACET_COUNTRY_OF_ORIGIN"
    FACET_DEGREE_OF_BRIGHTNESS = "FACET_DEGREE_OF_BRIGHTNESS"
    FACET_DEGREE_OF_SEXINESS = "FACET_DEGREE_OF_SEXINESS"
    FACET_DURATION = "FACET_DURATION"
    FACET_EXCLUDED_INGREDIENT = "FACET_EXCLUDED_INGREDIENT"
    FACET_FICTIONAL_CHARACTER = "FACET_FICTIONAL_CHARACTER"
    FACET_FILM_DIRECTOR = "FACET_FILM_DIRECTOR"
    FACET_GENRE = "FACET_GENRE"
    FACET_INTENDED_SPECIAL_OCCASION = "FACET_INTENDED_SPECIAL_OCCASION"
    FACET_LENGTH = "FACET_LENGTH"
    FACET_MATERIAL = "FACET_MATERIAL"
    FACET_MEDIA_PROVIDER = "FACET_MEDIA_PROVIDER"
    FACET_MUSIC_COMPOSER = "FACET_MUSIC_COMPOSER"
    FACET_ORIGINAL_MEDIA_PROVIDER = "FACET_ORIGINAL_MEDIA_PROVIDER"
    FACET_PRIMARY_GENRE = "FACET_PRIMARY_GENRE"
    FACET_PRODUCTION_COMPANY = "FACET_PRODUCTION_COMPANY"
    FACET_PUBLICATION_DATE = "FACET_PUBLICATION_DATE"
    FACET_RECENCY = "FACET_RECENCY"
    FACET_RELATED_ARTISTIC_WORK = "FACET_RELATED_ARTISTIC_WORK"
    FACET_RELEASE_DATE = "FACET_RELEASE_DATE"
    FACET_SECONDARY_GENRE = "FACET_SECONDARY_GENRE"
    FACET_SETTING_BY_FICTIONAL_LOCATION = "FACET_SETTING_BY_FICTIONAL_LOCATION"
    FACET_SETTING_BY_REAL_LOCATION = "FACET_SETTING_BY_REAL_LOCATION"
    FACET_SETTING_BY_TIME = "FACET_SETTING_BY_TIME"
    FACET_SUPPORTED_VIRTUAL_ASSISTANT = "FACET_SUPPORTED_VIRTUAL_ASSISTANT"
    FACET_TEMPERATURE = "FACET_TEMPERATURE"
    FACET_THEME = "FACET_THEME"
    FACET_TVM_ATTRIBUTE = "FACET_TVM_ATTRIBUTE"
    FACET_WEIGHT = "FACET_WEIGHT"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        definite: typing.Callable[[], T_Result],
        indefinite: typing.Callable[[], T_Result],
        feminine_determiner: typing.Callable[[], T_Result],
        feminine_adjective: typing.Callable[[], T_Result],
        ablative: typing.Callable[[], T_Result],
        adessive: typing.Callable[[], T_Result],
        allative: typing.Callable[[], T_Result],
        locative: typing.Callable[[], T_Result],
        across_from: typing.Callable[[], T_Result],
        behind: typing.Callable[[], T_Result],
        in_front: typing.Callable[[], T_Result],
        east: typing.Callable[[], T_Result],
        west: typing.Callable[[], T_Result],
        north: typing.Callable[[], T_Result],
        south: typing.Callable[[], T_Result],
        left: typing.Callable[[], T_Result],
        right: typing.Callable[[], T_Result],
        adjacent: typing.Callable[[], T_Result],
        genitive: typing.Callable[[], T_Result],
        accusative: typing.Callable[[], T_Result],
        instrumental: typing.Callable[[], T_Result],
        dative: typing.Callable[[], T_Result],
        causative: typing.Callable[[], T_Result],
        sociative: typing.Callable[[], T_Result],
        interrogative: typing.Callable[[], T_Result],
        prepositional: typing.Callable[[], T_Result],
        vocative: typing.Callable[[], T_Result],
        oblique: typing.Callable[[], T_Result],
        emphatic: typing.Callable[[], T_Result],
        message_recipient: typing.Callable[[], T_Result],
        message_initiator: typing.Callable[[], T_Result],
        my_possession: typing.Callable[[], T_Result],
        our_possession: typing.Callable[[], T_Result],
        your_singular_possession: typing.Callable[[], T_Result],
        your_plural_possession: typing.Callable[[], T_Result],
        your_polite_possession: typing.Callable[[], T_Result],
        translate_source_language: typing.Callable[[], T_Result],
        translate_target_language: typing.Callable[[], T_Result],
        new_modifier: typing.Callable[[], T_Result],
        recent_modifier: typing.Callable[[], T_Result],
        courtesy_word: typing.Callable[[], T_Result],
        generic_adposition: typing.Callable[[], T_Result],
        target_currency: typing.Callable[[], T_Result],
        source_currency: typing.Callable[[], T_Result],
        plural: typing.Callable[[], T_Result],
        conjunctive: typing.Callable[[], T_Result],
        opposition_conjunctive: typing.Callable[[], T_Result],
        masculine_honorific: typing.Callable[[], T_Result],
        feminine_honorific: typing.Callable[[], T_Result],
        generic_honorific: typing.Callable[[], T_Result],
        negative_superlative: typing.Callable[[], T_Result],
        superlative: typing.Callable[[], T_Result],
        facet_audience: typing.Callable[[], T_Result],
        facet_purpose: typing.Callable[[], T_Result],
        facet_exclusion: typing.Callable[[], T_Result],
        facet_setting_by_location: typing.Callable[[], T_Result],
        facet_decorative_pattern: typing.Callable[[], T_Result],
        facet_electronic_device_connectivity: typing.Callable[[], T_Result],
        facet_dietary_restriction: typing.Callable[[], T_Result],
        facet_actor: typing.Callable[[], T_Result],
        facet_adaptation_source: typing.Callable[[], T_Result],
        facet_age: typing.Callable[[], T_Result],
        facet_author: typing.Callable[[], T_Result],
        facet_author_of_adaptation_source: typing.Callable[[], T_Result],
        facet_award_nominated_for: typing.Callable[[], T_Result],
        facet_award_won: typing.Callable[[], T_Result],
        facet_battery_life: typing.Callable[[], T_Result],
        facet_battery_type: typing.Callable[[], T_Result],
        facet_brand: typing.Callable[[], T_Result],
        facet_color: typing.Callable[[], T_Result],
        facet_country_of_origin: typing.Callable[[], T_Result],
        facet_degree_of_brightness: typing.Callable[[], T_Result],
        facet_degree_of_sexiness: typing.Callable[[], T_Result],
        facet_duration: typing.Callable[[], T_Result],
        facet_excluded_ingredient: typing.Callable[[], T_Result],
        facet_fictional_character: typing.Callable[[], T_Result],
        facet_film_director: typing.Callable[[], T_Result],
        facet_genre: typing.Callable[[], T_Result],
        facet_intended_special_occasion: typing.Callable[[], T_Result],
        facet_length: typing.Callable[[], T_Result],
        facet_material: typing.Callable[[], T_Result],
        facet_media_provider: typing.Callable[[], T_Result],
        facet_music_composer: typing.Callable[[], T_Result],
        facet_original_media_provider: typing.Callable[[], T_Result],
        facet_primary_genre: typing.Callable[[], T_Result],
        facet_production_company: typing.Callable[[], T_Result],
        facet_publication_date: typing.Callable[[], T_Result],
        facet_recency: typing.Callable[[], T_Result],
        facet_related_artistic_work: typing.Callable[[], T_Result],
        facet_release_date: typing.Callable[[], T_Result],
        facet_secondary_genre: typing.Callable[[], T_Result],
        facet_setting_by_fictional_location: typing.Callable[[], T_Result],
        facet_setting_by_real_location: typing.Callable[[], T_Result],
        facet_setting_by_time: typing.Callable[[], T_Result],
        facet_supported_virtual_assistant: typing.Callable[[], T_Result],
        facet_temperature: typing.Callable[[], T_Result],
        facet_theme: typing.Callable[[], T_Result],
        facet_tvm_attribute: typing.Callable[[], T_Result],
        facet_weight: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.UNKNOWN:
            return unknown()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.DEFINITE:
            return definite()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.INDEFINITE:
            return indefinite()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FEMININE_DETERMINER:
            return feminine_determiner()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FEMININE_ADJECTIVE:
            return feminine_adjective()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.ABLATIVE:
            return ablative()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.ADESSIVE:
            return adessive()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.ALLATIVE:
            return allative()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.LOCATIVE:
            return locative()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.ACROSS_FROM:
            return across_from()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.BEHIND:
            return behind()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.IN_FRONT:
            return in_front()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.EAST:
            return east()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.WEST:
            return west()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.NORTH:
            return north()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.SOUTH:
            return south()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.LEFT:
            return left()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.RIGHT:
            return right()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.ADJACENT:
            return adjacent()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.GENITIVE:
            return genitive()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.ACCUSATIVE:
            return accusative()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.INSTRUMENTAL:
            return instrumental()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.DATIVE:
            return dative()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.CAUSATIVE:
            return causative()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.SOCIATIVE:
            return sociative()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.INTERROGATIVE:
            return interrogative()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.PREPOSITIONAL:
            return prepositional()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.VOCATIVE:
            return vocative()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.OBLIQUE:
            return oblique()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.EMPHATIC:
            return emphatic()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.MESSAGE_RECIPIENT:
            return message_recipient()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.MESSAGE_INITIATOR:
            return message_initiator()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.MY_POSSESSION:
            return my_possession()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.OUR_POSSESSION:
            return our_possession()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.YOUR_SINGULAR_POSSESSION:
            return your_singular_possession()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.YOUR_PLURAL_POSSESSION:
            return your_plural_possession()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.YOUR_POLITE_POSSESSION:
            return your_polite_possession()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.TRANSLATE_SOURCE_LANGUAGE:
            return translate_source_language()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.TRANSLATE_TARGET_LANGUAGE:
            return translate_target_language()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.NEW_MODIFIER:
            return new_modifier()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.RECENT_MODIFIER:
            return recent_modifier()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.COURTESY_WORD:
            return courtesy_word()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.GENERIC_ADPOSITION:
            return generic_adposition()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.TARGET_CURRENCY:
            return target_currency()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.SOURCE_CURRENCY:
            return source_currency()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.PLURAL:
            return plural()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.CONJUNCTIVE:
            return conjunctive()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.OPPOSITION_CONJUNCTIVE:
            return opposition_conjunctive()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.MASCULINE_HONORIFIC:
            return masculine_honorific()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FEMININE_HONORIFIC:
            return feminine_honorific()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.GENERIC_HONORIFIC:
            return generic_honorific()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.NEGATIVE_SUPERLATIVE:
            return negative_superlative()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.SUPERLATIVE:
            return superlative()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_AUDIENCE:
            return facet_audience()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_PURPOSE:
            return facet_purpose()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_EXCLUSION:
            return facet_exclusion()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_SETTING_BY_LOCATION:
            return facet_setting_by_location()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_DECORATIVE_PATTERN:
            return facet_decorative_pattern()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_ELECTRONIC_DEVICE_CONNECTIVITY:
            return facet_electronic_device_connectivity()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_DIETARY_RESTRICTION:
            return facet_dietary_restriction()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_ACTOR:
            return facet_actor()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_ADAPTATION_SOURCE:
            return facet_adaptation_source()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_AGE:
            return facet_age()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_AUTHOR:
            return facet_author()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_AUTHOR_OF_ADAPTATION_SOURCE:
            return facet_author_of_adaptation_source()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_AWARD_NOMINATED_FOR:
            return facet_award_nominated_for()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_AWARD_WON:
            return facet_award_won()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_BATTERY_LIFE:
            return facet_battery_life()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_BATTERY_TYPE:
            return facet_battery_type()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_BRAND:
            return facet_brand()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_COLOR:
            return facet_color()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_COUNTRY_OF_ORIGIN:
            return facet_country_of_origin()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_DEGREE_OF_BRIGHTNESS:
            return facet_degree_of_brightness()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_DEGREE_OF_SEXINESS:
            return facet_degree_of_sexiness()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_DURATION:
            return facet_duration()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_EXCLUDED_INGREDIENT:
            return facet_excluded_ingredient()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_FICTIONAL_CHARACTER:
            return facet_fictional_character()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_FILM_DIRECTOR:
            return facet_film_director()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_GENRE:
            return facet_genre()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_INTENDED_SPECIAL_OCCASION:
            return facet_intended_special_occasion()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_LENGTH:
            return facet_length()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_MATERIAL:
            return facet_material()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_MEDIA_PROVIDER:
            return facet_media_provider()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_MUSIC_COMPOSER:
            return facet_music_composer()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_ORIGINAL_MEDIA_PROVIDER:
            return facet_original_media_provider()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_PRIMARY_GENRE:
            return facet_primary_genre()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_PRODUCTION_COMPANY:
            return facet_production_company()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_PUBLICATION_DATE:
            return facet_publication_date()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_RECENCY:
            return facet_recency()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_RELATED_ARTISTIC_WORK:
            return facet_related_artistic_work()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_RELEASE_DATE:
            return facet_release_date()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_SECONDARY_GENRE:
            return facet_secondary_genre()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_SETTING_BY_FICTIONAL_LOCATION:
            return facet_setting_by_fictional_location()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_SETTING_BY_REAL_LOCATION:
            return facet_setting_by_real_location()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_SETTING_BY_TIME:
            return facet_setting_by_time()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_SUPPORTED_VIRTUAL_ASSISTANT:
            return facet_supported_virtual_assistant()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_TEMPERATURE:
            return facet_temperature()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_THEME:
            return facet_theme()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_TVM_ATTRIBUTE:
            return facet_tvm_attribute()
        if self is RepositoryWebrefLightweightTokensMatchedLightweightTokenType.FACET_WEIGHT:
            return facet_weight()
