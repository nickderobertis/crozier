

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdatePermissionsRequestDataComment(enum.StrEnum):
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
        if self is UpdatePermissionsRequestDataComment.NONE:
            return none()
        if self is UpdatePermissionsRequestDataComment.CREATE:
            return create()
        if self is UpdatePermissionsRequestDataComment.UPDATE:
            return update()
        if self is UpdatePermissionsRequestDataComment.FULL:
            return full()
