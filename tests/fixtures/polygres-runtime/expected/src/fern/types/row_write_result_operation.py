

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RowWriteResultOperation(enum.StrEnum):
    INSERTED = "inserted"
    UPSERTED = "upserted"
    IGNORED = "ignored"

    def visit(
        self,
        inserted: typing.Callable[[], T_Result],
        upserted: typing.Callable[[], T_Result],
        ignored: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RowWriteResultOperation.INSERTED:
            return inserted()
        if self is RowWriteResultOperation.UPSERTED:
            return upserted()
        if self is RowWriteResultOperation.IGNORED:
            return ignored()
