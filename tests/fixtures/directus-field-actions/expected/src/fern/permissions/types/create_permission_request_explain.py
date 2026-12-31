

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreatePermissionRequestExplain(enum.StrEnum):
    """
    If the user is required to leave a comment explaining what was changed.
    """

    NONE = "none"
    CREATE = "create"
    UPDATE = "update"
    ALWAYS = "always"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        create: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
        always: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreatePermissionRequestExplain.NONE:
            return none()
        if self is CreatePermissionRequestExplain.CREATE:
            return create()
        if self is CreatePermissionRequestExplain.UPDATE:
            return update()
        if self is CreatePermissionRequestExplain.ALWAYS:
            return always()
