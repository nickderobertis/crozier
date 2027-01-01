

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class RestartIngestionRequestFromBlock(enum.StrEnum):
    ZERO = "0"

    def visit(self, zero: typing.Callable[[], T_Result]) -> T_Result:
        if self is RestartIngestionRequestFromBlock.ZERO:
            return zero()
