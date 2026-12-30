

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PrincipalItemStatus(enum.StrEnum):
    ACTIVE = "active"
    DISABLED = "disabled"

    def visit(self, active: typing.Callable[[], T_Result], disabled: typing.Callable[[], T_Result]) -> T_Result:
        if self is PrincipalItemStatus.ACTIVE:
            return active()
        if self is PrincipalItemStatus.DISABLED:
            return disabled()
