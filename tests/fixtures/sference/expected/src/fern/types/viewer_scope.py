

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ViewerScope(enum.StrEnum):
    ORG = "org"
    DEPARTMENT = "department"
    SELF = "self"

    def visit(
        self,
        org: typing.Callable[[], T_Result],
        department: typing.Callable[[], T_Result],
        self_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ViewerScope.ORG:
            return org()
        if self is ViewerScope.DEPARTMENT:
            return department()
        if self is ViewerScope.SELF:
            return self_()
