

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SpeechS3LanguageIdentificationResultTopLanguageConfidence(enum.StrEnum):
    """
    Confidence interval of the top recognized language.
    """

    UNKNOWN_CONFIDENCE = "UNKNOWN_CONFIDENCE"
    NOT_CONFIDENT = "NOT_CONFIDENT"
    CONFIDENT = "CONFIDENT"
    HIGHLY_CONFIDENT = "HIGHLY_CONFIDENT"

    def visit(
        self,
        unknown_confidence: typing.Callable[[], T_Result],
        not_confident: typing.Callable[[], T_Result],
        confident: typing.Callable[[], T_Result],
        highly_confident: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SpeechS3LanguageIdentificationResultTopLanguageConfidence.UNKNOWN_CONFIDENCE:
            return unknown_confidence()
        if self is SpeechS3LanguageIdentificationResultTopLanguageConfidence.NOT_CONFIDENT:
            return not_confident()
        if self is SpeechS3LanguageIdentificationResultTopLanguageConfidence.CONFIDENT:
            return confident()
        if self is SpeechS3LanguageIdentificationResultTopLanguageConfidence.HIGHLY_CONFIDENT:
            return highly_confident()
