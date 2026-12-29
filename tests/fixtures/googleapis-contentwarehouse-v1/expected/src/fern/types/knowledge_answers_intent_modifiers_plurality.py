

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentModifiersPlurality(enum.StrEnum):
    UNKNOWN_PLURALITY = "UNKNOWN_PLURALITY"
    SINGULAR = "SINGULAR"
    PLURAL = "PLURAL"

    def visit(
        self,
        unknown_plurality: typing.Callable[[], T_Result],
        singular: typing.Callable[[], T_Result],
        plural: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentModifiersPlurality.UNKNOWN_PLURALITY:
            return unknown_plurality()
        if self is KnowledgeAnswersIntentModifiersPlurality.SINGULAR:
            return singular()
        if self is KnowledgeAnswersIntentModifiersPlurality.PLURAL:
            return plural()
