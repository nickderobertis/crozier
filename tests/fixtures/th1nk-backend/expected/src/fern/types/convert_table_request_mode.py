

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConvertTableRequestMode(enum.StrEnum):
    CREATE = "CREATE"
    EXTEND = "EXTEND"
    REPLACE = "REPLACE"
    RESTRUCTURE = "RESTRUCTURE"

    def visit(
        self,
        create: typing.Callable[[], T_Result],
        extend: typing.Callable[[], T_Result],
        replace: typing.Callable[[], T_Result],
        restructure: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConvertTableRequestMode.CREATE:
            return create()
        if self is ConvertTableRequestMode.EXTEND:
            return extend()
        if self is ConvertTableRequestMode.REPLACE:
            return replace()
        if self is ConvertTableRequestMode.RESTRUCTURE:
            return restructure()
