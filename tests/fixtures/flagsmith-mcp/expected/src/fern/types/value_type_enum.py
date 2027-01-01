

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ValueTypeEnum(enum.StrEnum):
    """
    * `int` - Integer
    * `unicode` - String
    * `bool` - Boolean
    * `float` - Float
    """

    INT = "int"
    UNICODE = "unicode"
    BOOL = "bool"
    FLOAT = "float"

    def visit(
        self,
        int_: typing.Callable[[], T_Result],
        unicode: typing.Callable[[], T_Result],
        bool_: typing.Callable[[], T_Result],
        float_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ValueTypeEnum.INT:
            return int_()
        if self is ValueTypeEnum.UNICODE:
            return unicode()
        if self is ValueTypeEnum.BOOL:
            return bool_()
        if self is ValueTypeEnum.FLOAT:
            return float_()
