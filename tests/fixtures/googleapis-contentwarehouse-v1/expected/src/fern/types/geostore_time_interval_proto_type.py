

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreTimeIntervalProtoType(enum.StrEnum):
    TYPE_OCCASION = "TYPE_OCCASION"
    TYPE_RANGE = "TYPE_RANGE"

    def visit(
        self, type_occasion: typing.Callable[[], T_Result], type_range: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is GeostoreTimeIntervalProtoType.TYPE_OCCASION:
            return type_occasion()
        if self is GeostoreTimeIntervalProtoType.TYPE_RANGE:
            return type_range()
