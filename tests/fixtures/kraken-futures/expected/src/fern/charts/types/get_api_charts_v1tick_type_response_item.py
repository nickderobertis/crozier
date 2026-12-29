

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiChartsV1TickTypeResponseItem(enum.StrEnum):
    PI_XRPUSD = "PI_XRPUSD"

    def visit(self, pi_xrpusd: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetApiChartsV1TickTypeResponseItem.PI_XRPUSD:
            return pi_xrpusd()
