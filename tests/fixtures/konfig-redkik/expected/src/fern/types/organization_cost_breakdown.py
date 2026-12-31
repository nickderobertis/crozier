

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrganizationCostBreakdown(enum.StrEnum):
    """
    Hide the cost breakdown in the customer & TI views
    """

    NONE = "NONE"
    FULL = "FULL"
    COMBINED_FEES = "COMBINED_FEES"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        full: typing.Callable[[], T_Result],
        combined_fees: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OrganizationCostBreakdown.NONE:
            return none()
        if self is OrganizationCostBreakdown.FULL:
            return full()
        if self is OrganizationCostBreakdown.COMBINED_FEES:
            return combined_fees()
