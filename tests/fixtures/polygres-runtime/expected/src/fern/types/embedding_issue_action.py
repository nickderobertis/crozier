

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EmbeddingIssueAction(enum.StrEnum):
    BILLING = "billing"
    SPENDING_SETTINGS = "spending_settings"
    SOURCE_ROWS = "source_rows"

    def visit(
        self,
        billing: typing.Callable[[], T_Result],
        spending_settings: typing.Callable[[], T_Result],
        source_rows: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EmbeddingIssueAction.BILLING:
            return billing()
        if self is EmbeddingIssueAction.SPENDING_SETTINGS:
            return spending_settings()
        if self is EmbeddingIssueAction.SOURCE_ROWS:
            return source_rows()
