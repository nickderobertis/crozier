

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQuerySaftSignalsNumber(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    SINGULAR = "SINGULAR"
    PLURAL = "PLURAL"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        singular: typing.Callable[[], T_Result],
        plural: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQuerySaftSignalsNumber.UNKNOWN:
            return unknown()
        if self is KnowledgeAnswersIntentQuerySaftSignalsNumber.SINGULAR:
            return singular()
        if self is KnowledgeAnswersIntentQuerySaftSignalsNumber.PLURAL:
            return plural()
