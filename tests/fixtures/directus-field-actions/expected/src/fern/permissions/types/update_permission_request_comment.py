

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdatePermissionRequestComment(enum.StrEnum):
    """
    If the user can post comments. `full`.
    """

    NONE = "none"
    CREATE = "create"
    UPDATE = "update"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        create: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UpdatePermissionRequestComment.NONE:
            return none()
        if self is UpdatePermissionRequestComment.CREATE:
            return create()
        if self is UpdatePermissionRequestComment.UPDATE:
            return update()
