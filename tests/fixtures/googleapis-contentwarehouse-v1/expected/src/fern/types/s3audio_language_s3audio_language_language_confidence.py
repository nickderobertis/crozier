

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class S3AudioLanguageS3AudioLanguageLanguageConfidence(enum.StrEnum):
    """
    Confidence interval of the recognized language.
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
        if self is S3AudioLanguageS3AudioLanguageLanguageConfidence.UNKNOWN_CONFIDENCE:
            return unknown_confidence()
        if self is S3AudioLanguageS3AudioLanguageLanguageConfidence.NOT_CONFIDENT:
            return not_confident()
        if self is S3AudioLanguageS3AudioLanguageLanguageConfidence.CONFIDENT:
            return confident()
        if self is S3AudioLanguageS3AudioLanguageLanguageConfidence.HIGHLY_CONFIDENT:
            return highly_confident()
