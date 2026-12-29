

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FixedPointSpecModelKey(enum.StrEnum):
    GRU_STREAM = "gru_stream"

    def visit(self, gru_stream: typing.Callable[[], T_Result]) -> T_Result:
        if self is FixedPointSpecModelKey.GRU_STREAM:
            return gru_stream()
