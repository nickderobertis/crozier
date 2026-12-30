

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DashboardIdEntityType(enum.StrEnum):
    """
    string
    """

    DASHBOARD = "DASHBOARD"

    def visit(self, dashboard: typing.Callable[[], T_Result]) -> T_Result:
        if self is DashboardIdEntityType.DASHBOARD:
            return dashboard()
