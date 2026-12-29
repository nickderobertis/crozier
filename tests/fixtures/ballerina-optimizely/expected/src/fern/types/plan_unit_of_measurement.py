

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PlanUnitOfMeasurement(enum.StrEnum):
    """
    The unit by which we measure the `usage` of this account
    """

    MONTHLY_UNIQUE_VISITORS = "Monthly Unique Visitors"
    IMPRESSIONS = "Impressions"

    def visit(
        self, monthly_unique_visitors: typing.Callable[[], T_Result], impressions: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is PlanUnitOfMeasurement.MONTHLY_UNIQUE_VISITORS:
            return monthly_unique_visitors()
        if self is PlanUnitOfMeasurement.IMPRESSIONS:
            return impressions()
