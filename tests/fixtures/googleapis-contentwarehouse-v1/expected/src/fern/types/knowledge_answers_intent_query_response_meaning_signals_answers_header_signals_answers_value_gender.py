

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryResponseMeaningSignalsAnswersHeaderSignalsAnswersValueGender(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    FEMALE = "FEMALE"
    MALE = "MALE"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        female: typing.Callable[[], T_Result],
        male: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQueryResponseMeaningSignalsAnswersHeaderSignalsAnswersValueGender.UNKNOWN:
            return unknown()
        if self is KnowledgeAnswersIntentQueryResponseMeaningSignalsAnswersHeaderSignalsAnswersValueGender.FEMALE:
            return female()
        if self is KnowledgeAnswersIntentQueryResponseMeaningSignalsAnswersHeaderSignalsAnswersValueGender.MALE:
            return male()
