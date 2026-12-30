

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectStatus(enum.StrEnum):
    ACTIVE = "Active"
    INACTIVE = "Inactive"

    def visit(self, active: typing.Callable[[], T_Result], inactive: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProjectStatus.ACTIVE:
            return active()
        if self is ProjectStatus.INACTIVE:
            return inactive()
