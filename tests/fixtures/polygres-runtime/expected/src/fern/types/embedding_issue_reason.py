

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EmbeddingIssueReason(enum.StrEnum):
    SERVICE_DELAY = "service_delay"
    ALLOWANCE = "allowance"
    CREDITS = "credits"
    SPENDING_DISABLED = "spending_disabled"
    SPENDING_LIMIT = "spending_limit"
    SOURCE_TEXT_TOO_LONG = "source_text_too_long"
    SOURCE_CHANGED = "source_changed"

    def visit(
        self,
        service_delay: typing.Callable[[], T_Result],
        allowance: typing.Callable[[], T_Result],
        credits: typing.Callable[[], T_Result],
        spending_disabled: typing.Callable[[], T_Result],
        spending_limit: typing.Callable[[], T_Result],
        source_text_too_long: typing.Callable[[], T_Result],
        source_changed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EmbeddingIssueReason.SERVICE_DELAY:
            return service_delay()
        if self is EmbeddingIssueReason.ALLOWANCE:
            return allowance()
        if self is EmbeddingIssueReason.CREDITS:
            return credits()
        if self is EmbeddingIssueReason.SPENDING_DISABLED:
            return spending_disabled()
        if self is EmbeddingIssueReason.SPENDING_LIMIT:
            return spending_limit()
        if self is EmbeddingIssueReason.SOURCE_TEXT_TOO_LONG:
            return source_text_too_long()
        if self is EmbeddingIssueReason.SOURCE_CHANGED:
            return source_changed()
