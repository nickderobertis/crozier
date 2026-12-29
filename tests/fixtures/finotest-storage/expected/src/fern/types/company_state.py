

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CompanyState(enum.StrEnum):
    ACTIVE = "Active"
    INACTIVE = "Inactive"

    def visit(self, active: typing.Callable[[], T_Result], inactive: typing.Callable[[], T_Result]) -> T_Result:
        if self is CompanyState.ACTIVE:
            return active()
        if self is CompanyState.INACTIVE:
            return inactive()
