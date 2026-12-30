

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WaveformSpecModulation(enum.StrEnum):
    SIXTY_FOUR_QAM = "64QAM"

    def visit(self, sixty_four_qam: typing.Callable[[], T_Result]) -> T_Result:
        if self is WaveformSpecModulation.SIXTY_FOUR_QAM:
            return sixty_four_qam()
