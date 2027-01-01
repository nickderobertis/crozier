

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiWorkspacesWsIdFinanceChartsBalanceRequestIncludeConfidential(enum.StrEnum):
    TRUE = "true"
    FALSE = "false"

    def visit(self, true: typing.Callable[[], T_Result], false: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetApiWorkspacesWsIdFinanceChartsBalanceRequestIncludeConfidential.TRUE:
            return true()
        if self is GetApiWorkspacesWsIdFinanceChartsBalanceRequestIncludeConfidential.FALSE:
            return false()
