

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class XbSettlementFlowSelectedConversionSlippageReason(enum.StrEnum):
    DEFAULT = "DEFAULT"
    CONFIG = "CONFIG"
    FLOW = "FLOW"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        config: typing.Callable[[], T_Result],
        flow: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is XbSettlementFlowSelectedConversionSlippageReason.DEFAULT:
            return default()
        if self is XbSettlementFlowSelectedConversionSlippageReason.CONFIG:
            return config()
        if self is XbSettlementFlowSelectedConversionSlippageReason.FLOW:
            return flow()
