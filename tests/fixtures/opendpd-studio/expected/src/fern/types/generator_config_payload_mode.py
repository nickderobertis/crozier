

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeneratorConfigPayloadMode(enum.StrEnum):
    RANDOM = "random"
    PRBS9 = "prbs9"
    PRBS15 = "prbs15"
    BITS = "bits"

    def visit(
        self,
        random: typing.Callable[[], T_Result],
        prbs9: typing.Callable[[], T_Result],
        prbs15: typing.Callable[[], T_Result],
        bits: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeneratorConfigPayloadMode.RANDOM:
            return random()
        if self is GeneratorConfigPayloadMode.PRBS9:
            return prbs9()
        if self is GeneratorConfigPayloadMode.PRBS15:
            return prbs15()
        if self is GeneratorConfigPayloadMode.BITS:
            return bits()
