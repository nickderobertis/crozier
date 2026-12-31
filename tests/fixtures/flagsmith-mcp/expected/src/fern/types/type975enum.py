

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Type975Enum(enum.StrEnum):
    """
    * `int` - Integer
    * `unicode` - String
    * `bool` - Boolean
    """

    INT = "int"
    UNICODE = "unicode"
    BOOL = "bool"

    def visit(
        self,
        int_: typing.Callable[[], T_Result],
        unicode: typing.Callable[[], T_Result],
        bool_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Type975Enum.INT:
            return int_()
        if self is Type975Enum.UNICODE:
            return unicode()
        if self is Type975Enum.BOOL:
            return bool_()
