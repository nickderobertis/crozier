

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActionsDefaultWorkflowPermissionsDefaultWorkflowPermissions(enum.StrEnum):
    READ = "read"
    WRITE = "write"

    def visit(self, read: typing.Callable[[], T_Result], write: typing.Callable[[], T_Result]) -> T_Result:
        if self is ActionsDefaultWorkflowPermissionsDefaultWorkflowPermissions.READ:
            return read()
        if self is ActionsDefaultWorkflowPermissionsDefaultWorkflowPermissions.WRITE:
            return write()
