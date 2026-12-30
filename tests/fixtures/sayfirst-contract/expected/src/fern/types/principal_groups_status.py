

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PrincipalGroupsStatus(enum.StrEnum):
    RESOLVED = "resolved"
    PARTIAL = "partial"
    UNKNOWN = "unknown"

    def visit(
        self,
        resolved: typing.Callable[[], T_Result],
        partial: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PrincipalGroupsStatus.RESOLVED:
            return resolved()
        if self is PrincipalGroupsStatus.PARTIAL:
            return partial()
        if self is PrincipalGroupsStatus.UNKNOWN:
            return unknown()
