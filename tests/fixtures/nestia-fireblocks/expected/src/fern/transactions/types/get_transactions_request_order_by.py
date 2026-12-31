

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetTransactionsRequestOrderBy(enum.StrEnum):
    CREATED_AT = "createdAt"
    LAST_UPDATED = "lastUpdated"

    def visit(self, created_at: typing.Callable[[], T_Result], last_updated: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetTransactionsRequestOrderBy.CREATED_AT:
            return created_at()
        if self is GetTransactionsRequestOrderBy.LAST_UPDATED:
            return last_updated()
