

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RowWriteRequestMode(enum.StrEnum):
    INSERT = "insert"
    UPSERT = "upsert"
    IGNORE = "ignore"

    def visit(
        self,
        insert: typing.Callable[[], T_Result],
        upsert: typing.Callable[[], T_Result],
        ignore: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RowWriteRequestMode.INSERT:
            return insert()
        if self is RowWriteRequestMode.UPSERT:
            return upsert()
        if self is RowWriteRequestMode.IGNORE:
            return ignore()
