

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResourceFlagCategory(enum.StrEnum):
    OUTDATED_CONTENT = "outdated_content"
    BIAS_OR_FRAMING = "bias_or_framing"
    FACTUAL_CONCERN = "factual_concern"
    SAFETY_CONCERN = "safety_concern"
    MISLEADING_MATCH = "misleading_match"

    def visit(
        self,
        outdated_content: typing.Callable[[], T_Result],
        bias_or_framing: typing.Callable[[], T_Result],
        factual_concern: typing.Callable[[], T_Result],
        safety_concern: typing.Callable[[], T_Result],
        misleading_match: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResourceFlagCategory.OUTDATED_CONTENT:
            return outdated_content()
        if self is ResourceFlagCategory.BIAS_OR_FRAMING:
            return bias_or_framing()
        if self is ResourceFlagCategory.FACTUAL_CONCERN:
            return factual_concern()
        if self is ResourceFlagCategory.SAFETY_CONCERN:
            return safety_concern()
        if self is ResourceFlagCategory.MISLEADING_MATCH:
            return misleading_match()
