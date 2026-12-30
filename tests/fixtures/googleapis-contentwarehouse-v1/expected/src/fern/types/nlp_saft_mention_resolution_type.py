

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftMentionResolutionType(enum.StrEnum):
    MATCH = "MATCH"
    BROADER_MATCH = "BROADER_MATCH"

    def visit(self, match: typing.Callable[[], T_Result], broader_match: typing.Callable[[], T_Result]) -> T_Result:
        if self is NlpSaftMentionResolutionType.MATCH:
            return match()
        if self is NlpSaftMentionResolutionType.BROADER_MATCH:
            return broader_match()
