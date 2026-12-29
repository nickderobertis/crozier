

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EmbeddingIssueState(enum.StrEnum):
    RECOVERING = "recovering"
    ACTION_REQUIRED = "action_required"
    INVESTIGATION = "investigation"

    def visit(
        self,
        recovering: typing.Callable[[], T_Result],
        action_required: typing.Callable[[], T_Result],
        investigation: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EmbeddingIssueState.RECOVERING:
            return recovering()
        if self is EmbeddingIssueState.ACTION_REQUIRED:
            return action_required()
        if self is EmbeddingIssueState.INVESTIGATION:
            return investigation()
