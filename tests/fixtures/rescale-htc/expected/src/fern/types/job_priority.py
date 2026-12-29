

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class JobPriority(enum.StrEnum):
    ON_DEMAND_PRIORITY = "ON_DEMAND_PRIORITY"
    ON_DEMAND_ECONOMY = "ON_DEMAND_ECONOMY"

    def visit(
        self, on_demand_priority: typing.Callable[[], T_Result], on_demand_economy: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is JobPriority.ON_DEMAND_PRIORITY:
            return on_demand_priority()
        if self is JobPriority.ON_DEMAND_ECONOMY:
            return on_demand_economy()
