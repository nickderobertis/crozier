

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ClientAccessRightAccessPermission(enum.StrEnum):
    """
    Type of access to be allowed for the client.
    """

    NO_ACCESS = "NoAccess"
    READ_ONLY = "ReadOnly"
    READ_WRITE = "ReadWrite"

    def visit(
        self,
        no_access: typing.Callable[[], T_Result],
        read_only: typing.Callable[[], T_Result],
        read_write: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ClientAccessRightAccessPermission.NO_ACCESS:
            return no_access()
        if self is ClientAccessRightAccessPermission.READ_ONLY:
            return read_only()
        if self is ClientAccessRightAccessPermission.READ_WRITE:
            return read_write()
