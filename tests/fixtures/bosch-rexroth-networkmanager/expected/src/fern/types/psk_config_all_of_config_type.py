

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PskConfigAllOfConfigType(enum.StrEnum):
    PSK = "psk"

    def visit(self, psk: typing.Callable[[], T_Result]) -> T_Result:
        if self is PskConfigAllOfConfigType.PSK:
            return psk()
