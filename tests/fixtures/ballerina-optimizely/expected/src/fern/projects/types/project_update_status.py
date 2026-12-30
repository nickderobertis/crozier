

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectUpdateStatus(enum.StrEnum):
    """
    The current status of the Project
    """

    ACTIVE = "active"
    ARCHIVED = "archived"

    def visit(self, active: typing.Callable[[], T_Result], archived: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProjectUpdateStatus.ACTIVE:
            return active()
        if self is ProjectUpdateStatus.ARCHIVED:
            return archived()
