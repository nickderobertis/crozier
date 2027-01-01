

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TeamworkTagType(enum.StrEnum):
    STANDARD = "standard"
    UNKNOWN_FUTURE_VALUE = "unknownFutureValue"

    def visit(
        self, standard: typing.Callable[[], T_Result], unknown_future_value: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is TeamworkTagType.STANDARD:
            return standard()
        if self is TeamworkTagType.UNKNOWN_FUTURE_VALUE:
            return unknown_future_value()
