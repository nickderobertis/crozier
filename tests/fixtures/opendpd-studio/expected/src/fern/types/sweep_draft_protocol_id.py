

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SweepDraftProtocolId(enum.StrEnum):
    SWEEP_V1 = "sweep-v1"

    def visit(self, sweep_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is SweepDraftProtocolId.SWEEP_V1:
            return sweep_v1()
