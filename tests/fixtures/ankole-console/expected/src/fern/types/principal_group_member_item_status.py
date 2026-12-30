

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PrincipalGroupMemberItemStatus(enum.StrEnum):
    ACTIVE = "active"
    DISABLED = "disabled"

    def visit(self, active: typing.Callable[[], T_Result], disabled: typing.Callable[[], T_Result]) -> T_Result:
        if self is PrincipalGroupMemberItemStatus.ACTIVE:
            return active()
        if self is PrincipalGroupMemberItemStatus.DISABLED:
            return disabled()
