

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityQrewritePersonalContactDataRecognitionAlternateSource(enum.StrEnum):
    """
    If not none, then it indicates the personal contact data is alternate and how the alternate is fulfilled.
    """

    NONE = "NONE"
    S3HYPOTHESES = "S3_HYPOTHESES"
    GENIE_QUERY_ALTERNATIVES = "GENIE_QUERY_ALTERNATIVES"
    NAME_CORRECTION_LOG = "NAME_CORRECTION_LOG"
    FUZZY_CONTACT_MATCH = "FUZZY_CONTACT_MATCH"
    NEURAL_CONTACT_MATCH = "NEURAL_CONTACT_MATCH"
    NEURAL_CONTACT_MATCH_DARK_LAUNCH = "NEURAL_CONTACT_MATCH_DARK_LAUNCH"
    PERSONALIZED_NAME_CORRECTION_LOG = "PERSONALIZED_NAME_CORRECTION_LOG"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        s3hypotheses: typing.Callable[[], T_Result],
        genie_query_alternatives: typing.Callable[[], T_Result],
        name_correction_log: typing.Callable[[], T_Result],
        fuzzy_contact_match: typing.Callable[[], T_Result],
        neural_contact_match: typing.Callable[[], T_Result],
        neural_contact_match_dark_launch: typing.Callable[[], T_Result],
        personalized_name_correction_log: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityQrewritePersonalContactDataRecognitionAlternateSource.NONE:
            return none()
        if self is QualityQrewritePersonalContactDataRecognitionAlternateSource.S3HYPOTHESES:
            return s3hypotheses()
        if self is QualityQrewritePersonalContactDataRecognitionAlternateSource.GENIE_QUERY_ALTERNATIVES:
            return genie_query_alternatives()
        if self is QualityQrewritePersonalContactDataRecognitionAlternateSource.NAME_CORRECTION_LOG:
            return name_correction_log()
        if self is QualityQrewritePersonalContactDataRecognitionAlternateSource.FUZZY_CONTACT_MATCH:
            return fuzzy_contact_match()
        if self is QualityQrewritePersonalContactDataRecognitionAlternateSource.NEURAL_CONTACT_MATCH:
            return neural_contact_match()
        if self is QualityQrewritePersonalContactDataRecognitionAlternateSource.NEURAL_CONTACT_MATCH_DARK_LAUNCH:
            return neural_contact_match_dark_launch()
        if self is QualityQrewritePersonalContactDataRecognitionAlternateSource.PERSONALIZED_NAME_CORRECTION_LOG:
            return personalized_name_correction_log()
