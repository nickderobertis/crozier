

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersSensitivitySensitivityType(enum.StrEnum):
    """
    Sensitivity type. See the enum definition below.
    """

    UNKNOWN_TYPE = "UNKNOWN_TYPE"
    INTENT = "INTENT"
    CONTEXTUAL = "CONTEXTUAL"

    def visit(
        self,
        unknown_type: typing.Callable[[], T_Result],
        intent: typing.Callable[[], T_Result],
        contextual: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersSensitivitySensitivityType.UNKNOWN_TYPE:
            return unknown_type()
        if self is KnowledgeAnswersSensitivitySensitivityType.INTENT:
            return intent()
        if self is KnowledgeAnswersSensitivitySensitivityType.CONTEXTUAL:
            return contextual()
