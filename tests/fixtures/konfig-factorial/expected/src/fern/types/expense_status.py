

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExpenseStatus(enum.StrEnum):
    DRAFT = "draft"
    PUBLISHED = "published"

    def visit(self, draft: typing.Callable[[], T_Result], published: typing.Callable[[], T_Result]) -> T_Result:
        if self is ExpenseStatus.DRAFT:
            return draft()
        if self is ExpenseStatus.PUBLISHED:
            return published()
