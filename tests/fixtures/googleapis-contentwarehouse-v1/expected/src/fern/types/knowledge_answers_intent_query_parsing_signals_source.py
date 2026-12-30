

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryParsingSignalsSource(enum.StrEnum):
    """
    The parser that calibrated the parsing score below.
    """

    UNKNOWN_PARSING_SOURCE = "UNKNOWN_PARSING_SOURCE"
    SAGE = "SAGE"
    UNSTRUCTURED_INTENTS = "UNSTRUCTURED_INTENTS"
    NSP = "NSP"
    AQUA = "AQUA"
    PHONE_GENIE = "PHONE_GENIE"

    def visit(
        self,
        unknown_parsing_source: typing.Callable[[], T_Result],
        sage: typing.Callable[[], T_Result],
        unstructured_intents: typing.Callable[[], T_Result],
        nsp: typing.Callable[[], T_Result],
        aqua: typing.Callable[[], T_Result],
        phone_genie: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQueryParsingSignalsSource.UNKNOWN_PARSING_SOURCE:
            return unknown_parsing_source()
        if self is KnowledgeAnswersIntentQueryParsingSignalsSource.SAGE:
            return sage()
        if self is KnowledgeAnswersIntentQueryParsingSignalsSource.UNSTRUCTURED_INTENTS:
            return unstructured_intents()
        if self is KnowledgeAnswersIntentQueryParsingSignalsSource.NSP:
            return nsp()
        if self is KnowledgeAnswersIntentQueryParsingSignalsSource.AQUA:
            return aqua()
        if self is KnowledgeAnswersIntentQueryParsingSignalsSource.PHONE_GENIE:
            return phone_genie()
