

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EmbeddingIssueRowReason(enum.StrEnum):
    SOURCE_TEXT_TOO_LONG = "source_text_too_long"
    SOURCE_CHANGED = "source_changed"

    def visit(
        self, source_text_too_long: typing.Callable[[], T_Result], source_changed: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is EmbeddingIssueRowReason.SOURCE_TEXT_TOO_LONG:
            return source_text_too_long()
        if self is EmbeddingIssueRowReason.SOURCE_CHANGED:
            return source_changed()
