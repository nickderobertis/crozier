

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventPermissionAskedType(enum.StrEnum):
    PERMISSION_ASKED = "permission.asked"

    def visit(self, permission_asked: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventPermissionAskedType.PERMISSION_ASKED:
            return permission_asked()
