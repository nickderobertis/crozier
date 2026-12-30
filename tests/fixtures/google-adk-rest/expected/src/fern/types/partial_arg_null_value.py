

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PartialArgNullValue(enum.StrEnum):
    NULL_VALUE = "NULL_VALUE"

    def visit(self, null_value: typing.Callable[[], T_Result]) -> T_Result:
        if self is PartialArgNullValue.NULL_VALUE:
            return null_value()
