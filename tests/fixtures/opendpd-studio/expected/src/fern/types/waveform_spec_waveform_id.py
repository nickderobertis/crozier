

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WaveformSpecWaveformId(enum.StrEnum):
    OFDM_LTE20V1 = "ofdm-lte20-v1"

    def visit(self, ofdm_lte20v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is WaveformSpecWaveformId.OFDM_LTE20V1:
            return ofdm_lte20v1()
