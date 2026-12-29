

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsCommunicationRecipientNumberAnnotationSource(enum.StrEnum):
    UNKNOWN_NUMBER_ANNOTATOR = "UNKNOWN_NUMBER_ANNOTATOR"
    PHONE_NUMBER_ANNOTATOR = "PHONE_NUMBER_ANNOTATOR"
    NUMBER_ANNOTATOR = "NUMBER_ANNOTATOR"
    MANUAL = "MANUAL"

    def visit(
        self,
        unknown_number_annotator: typing.Callable[[], T_Result],
        phone_number_annotator: typing.Callable[[], T_Result],
        number_annotator: typing.Callable[[], T_Result],
        manual: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsCommunicationRecipientNumberAnnotationSource.UNKNOWN_NUMBER_ANNOTATOR:
            return unknown_number_annotator()
        if self is NlpSemanticParsingModelsCommunicationRecipientNumberAnnotationSource.PHONE_NUMBER_ANNOTATOR:
            return phone_number_annotator()
        if self is NlpSemanticParsingModelsCommunicationRecipientNumberAnnotationSource.NUMBER_ANNOTATOR:
            return number_annotator()
        if self is NlpSemanticParsingModelsCommunicationRecipientNumberAnnotationSource.MANUAL:
            return manual()
