

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MemberItemMonthlyLimitSource(enum.StrEnum):
    OVERRIDE = "override"
    DEPARTMENT = "department"
    ORG = "org"
    NONE = "none"

    def visit(
        self,
        override: typing.Callable[[], T_Result],
        department: typing.Callable[[], T_Result],
        org: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MemberItemMonthlyLimitSource.OVERRIDE:
            return override()
        if self is MemberItemMonthlyLimitSource.DEPARTMENT:
            return department()
        if self is MemberItemMonthlyLimitSource.ORG:
            return org()
        if self is MemberItemMonthlyLimitSource.NONE:
            return none()
