

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefLexicalRangeCategory(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    RELATIONAL_ADJECTIVE = "RELATIONAL_ADJECTIVE"
    SUPERLATIVE = "SUPERLATIVE"
    PLURAL = "PLURAL"
    FEMALE = "FEMALE"
    ASPECT = "ASPECT"
    GEO_CONNECTOR = "GEO_CONNECTOR"
    TARGET_AUDIENCE = "TARGET_AUDIENCE"
    TARGET_PURPOSE = "TARGET_PURPOSE"
    SETTING_BY_LOCATION = "SETTING_BY_LOCATION"
    DECORATIVE_PATTERN = "DECORATIVE_PATTERN"
    ELECTRONIC_DEVICE_CONNECTIVITY = "ELECTRONIC_DEVICE_CONNECTIVITY"
    DIETARY_RESTRICTION = "DIETARY_RESTRICTION"
    ACTOR = "ACTOR"
    ADAPTATION_SOURCE = "ADAPTATION_SOURCE"
    AGE = "AGE"
    AUTHOR = "AUTHOR"
    AUTHOR_OF_ADAPTATION_SOURCE = "AUTHOR_OF_ADAPTATION_SOURCE"
    AWARD_NOMINATED_FOR = "AWARD_NOMINATED_FOR"
    AWARD_WON = "AWARD_WON"
    BATTERY_LIFE = "BATTERY_LIFE"
    BATTERY_TYPE = "BATTERY_TYPE"
    BRAND = "BRAND"
    COLOR = "COLOR"
    COUNTRY_OF_ORIGIN = "COUNTRY_OF_ORIGIN"
    DEGREE_OF_BRIGHTNESS = "DEGREE_OF_BRIGHTNESS"
    DEGREE_OF_SEXINESS = "DEGREE_OF_SEXINESS"
    DURATION = "DURATION"
    EXCLUDED_INGREDIENT = "EXCLUDED_INGREDIENT"
    FICTIONAL_CHARACTER = "FICTIONAL_CHARACTER"
    FILM_DIRECTOR = "FILM_DIRECTOR"
    GENRE = "GENRE"
    INTENDED_SPECIAL_OCCASION = "INTENDED_SPECIAL_OCCASION"
    LENGTH = "LENGTH"
    MATERIAL = "MATERIAL"
    MEDIA_PROVIDER = "MEDIA_PROVIDER"
    MUSIC_COMPOSER = "MUSIC_COMPOSER"
    ORIGINAL_MEDIA_PROVIDER = "ORIGINAL_MEDIA_PROVIDER"
    PRIMARY_GENRE = "PRIMARY_GENRE"
    PRODUCTION_COMPANY = "PRODUCTION_COMPANY"
    PUBLICATION_DATE = "PUBLICATION_DATE"
    RECENCY = "RECENCY"
    RELATED_ARTISTIC_WORK = "RELATED_ARTISTIC_WORK"
    RELEASE_DATE = "RELEASE_DATE"
    SECONDARY_GENRE = "SECONDARY_GENRE"
    SETTING_BY_FICTIONAL_LOCATION = "SETTING_BY_FICTIONAL_LOCATION"
    SETTING_BY_REAL_LOCATION = "SETTING_BY_REAL_LOCATION"
    SETTING_BY_TIME = "SETTING_BY_TIME"
    SUPPORTED_VIRTUAL_ASSISTANT = "SUPPORTED_VIRTUAL_ASSISTANT"
    TEMPERATURE = "TEMPERATURE"
    THEME = "THEME"
    TVM_ATTRIBUTE = "TVM_ATTRIBUTE"
    WEIGHT = "WEIGHT"
    EXCLUSION = "EXCLUSION"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        relational_adjective: typing.Callable[[], T_Result],
        superlative: typing.Callable[[], T_Result],
        plural: typing.Callable[[], T_Result],
        female: typing.Callable[[], T_Result],
        aspect: typing.Callable[[], T_Result],
        geo_connector: typing.Callable[[], T_Result],
        target_audience: typing.Callable[[], T_Result],
        target_purpose: typing.Callable[[], T_Result],
        setting_by_location: typing.Callable[[], T_Result],
        decorative_pattern: typing.Callable[[], T_Result],
        electronic_device_connectivity: typing.Callable[[], T_Result],
        dietary_restriction: typing.Callable[[], T_Result],
        actor: typing.Callable[[], T_Result],
        adaptation_source: typing.Callable[[], T_Result],
        age: typing.Callable[[], T_Result],
        author: typing.Callable[[], T_Result],
        author_of_adaptation_source: typing.Callable[[], T_Result],
        award_nominated_for: typing.Callable[[], T_Result],
        award_won: typing.Callable[[], T_Result],
        battery_life: typing.Callable[[], T_Result],
        battery_type: typing.Callable[[], T_Result],
        brand: typing.Callable[[], T_Result],
        color: typing.Callable[[], T_Result],
        country_of_origin: typing.Callable[[], T_Result],
        degree_of_brightness: typing.Callable[[], T_Result],
        degree_of_sexiness: typing.Callable[[], T_Result],
        duration: typing.Callable[[], T_Result],
        excluded_ingredient: typing.Callable[[], T_Result],
        fictional_character: typing.Callable[[], T_Result],
        film_director: typing.Callable[[], T_Result],
        genre: typing.Callable[[], T_Result],
        intended_special_occasion: typing.Callable[[], T_Result],
        length: typing.Callable[[], T_Result],
        material: typing.Callable[[], T_Result],
        media_provider: typing.Callable[[], T_Result],
        music_composer: typing.Callable[[], T_Result],
        original_media_provider: typing.Callable[[], T_Result],
        primary_genre: typing.Callable[[], T_Result],
        production_company: typing.Callable[[], T_Result],
        publication_date: typing.Callable[[], T_Result],
        recency: typing.Callable[[], T_Result],
        related_artistic_work: typing.Callable[[], T_Result],
        release_date: typing.Callable[[], T_Result],
        secondary_genre: typing.Callable[[], T_Result],
        setting_by_fictional_location: typing.Callable[[], T_Result],
        setting_by_real_location: typing.Callable[[], T_Result],
        setting_by_time: typing.Callable[[], T_Result],
        supported_virtual_assistant: typing.Callable[[], T_Result],
        temperature: typing.Callable[[], T_Result],
        theme: typing.Callable[[], T_Result],
        tvm_attribute: typing.Callable[[], T_Result],
        weight: typing.Callable[[], T_Result],
        exclusion: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefLexicalRangeCategory.UNKNOWN:
            return unknown()
        if self is RepositoryWebrefLexicalRangeCategory.RELATIONAL_ADJECTIVE:
            return relational_adjective()
        if self is RepositoryWebrefLexicalRangeCategory.SUPERLATIVE:
            return superlative()
        if self is RepositoryWebrefLexicalRangeCategory.PLURAL:
            return plural()
        if self is RepositoryWebrefLexicalRangeCategory.FEMALE:
            return female()
        if self is RepositoryWebrefLexicalRangeCategory.ASPECT:
            return aspect()
        if self is RepositoryWebrefLexicalRangeCategory.GEO_CONNECTOR:
            return geo_connector()
        if self is RepositoryWebrefLexicalRangeCategory.TARGET_AUDIENCE:
            return target_audience()
        if self is RepositoryWebrefLexicalRangeCategory.TARGET_PURPOSE:
            return target_purpose()
        if self is RepositoryWebrefLexicalRangeCategory.SETTING_BY_LOCATION:
            return setting_by_location()
        if self is RepositoryWebrefLexicalRangeCategory.DECORATIVE_PATTERN:
            return decorative_pattern()
        if self is RepositoryWebrefLexicalRangeCategory.ELECTRONIC_DEVICE_CONNECTIVITY:
            return electronic_device_connectivity()
        if self is RepositoryWebrefLexicalRangeCategory.DIETARY_RESTRICTION:
            return dietary_restriction()
        if self is RepositoryWebrefLexicalRangeCategory.ACTOR:
            return actor()
        if self is RepositoryWebrefLexicalRangeCategory.ADAPTATION_SOURCE:
            return adaptation_source()
        if self is RepositoryWebrefLexicalRangeCategory.AGE:
            return age()
        if self is RepositoryWebrefLexicalRangeCategory.AUTHOR:
            return author()
        if self is RepositoryWebrefLexicalRangeCategory.AUTHOR_OF_ADAPTATION_SOURCE:
            return author_of_adaptation_source()
        if self is RepositoryWebrefLexicalRangeCategory.AWARD_NOMINATED_FOR:
            return award_nominated_for()
        if self is RepositoryWebrefLexicalRangeCategory.AWARD_WON:
            return award_won()
        if self is RepositoryWebrefLexicalRangeCategory.BATTERY_LIFE:
            return battery_life()
        if self is RepositoryWebrefLexicalRangeCategory.BATTERY_TYPE:
            return battery_type()
        if self is RepositoryWebrefLexicalRangeCategory.BRAND:
            return brand()
        if self is RepositoryWebrefLexicalRangeCategory.COLOR:
            return color()
        if self is RepositoryWebrefLexicalRangeCategory.COUNTRY_OF_ORIGIN:
            return country_of_origin()
        if self is RepositoryWebrefLexicalRangeCategory.DEGREE_OF_BRIGHTNESS:
            return degree_of_brightness()
        if self is RepositoryWebrefLexicalRangeCategory.DEGREE_OF_SEXINESS:
            return degree_of_sexiness()
        if self is RepositoryWebrefLexicalRangeCategory.DURATION:
            return duration()
        if self is RepositoryWebrefLexicalRangeCategory.EXCLUDED_INGREDIENT:
            return excluded_ingredient()
        if self is RepositoryWebrefLexicalRangeCategory.FICTIONAL_CHARACTER:
            return fictional_character()
        if self is RepositoryWebrefLexicalRangeCategory.FILM_DIRECTOR:
            return film_director()
        if self is RepositoryWebrefLexicalRangeCategory.GENRE:
            return genre()
        if self is RepositoryWebrefLexicalRangeCategory.INTENDED_SPECIAL_OCCASION:
            return intended_special_occasion()
        if self is RepositoryWebrefLexicalRangeCategory.LENGTH:
            return length()
        if self is RepositoryWebrefLexicalRangeCategory.MATERIAL:
            return material()
        if self is RepositoryWebrefLexicalRangeCategory.MEDIA_PROVIDER:
            return media_provider()
        if self is RepositoryWebrefLexicalRangeCategory.MUSIC_COMPOSER:
            return music_composer()
        if self is RepositoryWebrefLexicalRangeCategory.ORIGINAL_MEDIA_PROVIDER:
            return original_media_provider()
        if self is RepositoryWebrefLexicalRangeCategory.PRIMARY_GENRE:
            return primary_genre()
        if self is RepositoryWebrefLexicalRangeCategory.PRODUCTION_COMPANY:
            return production_company()
        if self is RepositoryWebrefLexicalRangeCategory.PUBLICATION_DATE:
            return publication_date()
        if self is RepositoryWebrefLexicalRangeCategory.RECENCY:
            return recency()
        if self is RepositoryWebrefLexicalRangeCategory.RELATED_ARTISTIC_WORK:
            return related_artistic_work()
        if self is RepositoryWebrefLexicalRangeCategory.RELEASE_DATE:
            return release_date()
        if self is RepositoryWebrefLexicalRangeCategory.SECONDARY_GENRE:
            return secondary_genre()
        if self is RepositoryWebrefLexicalRangeCategory.SETTING_BY_FICTIONAL_LOCATION:
            return setting_by_fictional_location()
        if self is RepositoryWebrefLexicalRangeCategory.SETTING_BY_REAL_LOCATION:
            return setting_by_real_location()
        if self is RepositoryWebrefLexicalRangeCategory.SETTING_BY_TIME:
            return setting_by_time()
        if self is RepositoryWebrefLexicalRangeCategory.SUPPORTED_VIRTUAL_ASSISTANT:
            return supported_virtual_assistant()
        if self is RepositoryWebrefLexicalRangeCategory.TEMPERATURE:
            return temperature()
        if self is RepositoryWebrefLexicalRangeCategory.THEME:
            return theme()
        if self is RepositoryWebrefLexicalRangeCategory.TVM_ATTRIBUTE:
            return tvm_attribute()
        if self is RepositoryWebrefLexicalRangeCategory.WEIGHT:
            return weight()
        if self is RepositoryWebrefLexicalRangeCategory.EXCLUSION:
            return exclusion()
