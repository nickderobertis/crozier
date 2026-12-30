

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeploymentResponsePerformance(enum.StrEnum):
    COST_SAVING = "cost_saving"
    STANDARD = "standard"
    TURBO = "turbo"

    def visit(
        self,
        cost_saving: typing.Callable[[], T_Result],
        standard: typing.Callable[[], T_Result],
        turbo: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeploymentResponsePerformance.COST_SAVING:
            return cost_saving()
        if self is DeploymentResponsePerformance.STANDARD:
            return standard()
        if self is DeploymentResponsePerformance.TURBO:
            return turbo()
