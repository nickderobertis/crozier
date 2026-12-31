

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrganizationFormDtoCostBreakdown(enum.StrEnum):
    NONE = "NONE"
    FULL = "FULL"
    COMBINED_FEES = "COMBINED_FEES"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        full: typing.Callable[[], T_Result],
        combined_fees: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OrganizationFormDtoCostBreakdown.NONE:
            return none()
        if self is OrganizationFormDtoCostBreakdown.FULL:
            return full()
        if self is OrganizationFormDtoCostBreakdown.COMBINED_FEES:
            return combined_fees()
