

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguageCode(enum.StrEnum):
    """
    Language-code used for identifying the locale of the document. 'language' and 'country' above are used for web-based documents, representing the detected language of the document and the country it was crawled from. The language code here, however, rather represents an artifical language_code applied to manually translated webpages (e.g. feeds), for instance for the pidgin-usecase. They are limited to the set of III-codes being supported by the client, yet are beyond the enum in 'language', e.g. to support variants of English across different countries.
    """

    LANGCODE_UNKNOWN = "LANGCODE_UNKNOWN"
    LANGCODE_EN_US = "LANGCODE_EN_US"
    LANGCODE_EN_AU = "LANGCODE_EN_AU"
    LANGCODE_EN_CA = "LANGCODE_EN_CA"
    LANGCODE_DE_DE = "LANGCODE_DE_DE"
    LANGCODE_FR_FR = "LANGCODE_FR_FR"
    LANGCODE_FR_CA = "LANGCODE_FR_CA"

    def visit(
        self,
        langcode_unknown: typing.Callable[[], T_Result],
        langcode_en_us: typing.Callable[[], T_Result],
        langcode_en_au: typing.Callable[[], T_Result],
        langcode_en_ca: typing.Callable[[], T_Result],
        langcode_de_de: typing.Callable[[], T_Result],
        langcode_fr_fr: typing.Callable[[], T_Result],
        langcode_fr_ca: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguageCode.LANGCODE_UNKNOWN:
            return langcode_unknown()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguageCode.LANGCODE_EN_US:
            return langcode_en_us()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguageCode.LANGCODE_EN_AU:
            return langcode_en_au()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguageCode.LANGCODE_EN_CA:
            return langcode_en_ca()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguageCode.LANGCODE_DE_DE:
            return langcode_de_de()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguageCode.LANGCODE_FR_FR:
            return langcode_fr_fr()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoLanguageCode.LANGCODE_FR_CA:
            return langcode_fr_ca()
