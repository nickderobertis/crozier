

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreatePermissionRequestComment(enum.StrEnum):
    """
    If the user can post comments.
    """

    NONE = "none"
    CREATE = "create"
    UPDATE = "update"
    FULL = "full"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        create: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
        full: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreatePermissionRequestComment.NONE:
            return none()
        if self is CreatePermissionRequestComment.CREATE:
            return create()
        if self is CreatePermissionRequestComment.UPDATE:
            return update()
        if self is CreatePermissionRequestComment.FULL:
            return full()
