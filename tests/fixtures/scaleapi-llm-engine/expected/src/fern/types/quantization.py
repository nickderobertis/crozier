

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Quantization(enum.StrEnum):
    BITSANDBYTES = "bitsandbytes"
    AWQ = "awq"

    def visit(self, bitsandbytes: typing.Callable[[], T_Result], awq: typing.Callable[[], T_Result]) -> T_Result:
        if self is Quantization.BITSANDBYTES:
            return bitsandbytes()
        if self is Quantization.AWQ:
            return awq()
