

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventPermissionRepliedType(enum.StrEnum):
    PERMISSION_REPLIED = "permission.replied"

    def visit(self, permission_replied: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventPermissionRepliedType.PERMISSION_REPLIED:
            return permission_replied()
