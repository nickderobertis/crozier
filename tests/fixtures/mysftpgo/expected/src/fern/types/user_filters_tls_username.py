

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserFiltersTlsUsername(enum.StrEnum):
    """
    defines the TLS certificate field to use as username. For FTP clients it must match the name provided using the "USER" command. For WebDAV, if no username is provided, the CN will be used as username. For WebDAV clients it must match the implicit or provided username. Ignored if mutual TLS is disabled
    """

    NONE = "None"
    COMMON_NAME = "CommonName"

    def visit(self, none: typing.Callable[[], T_Result], common_name: typing.Callable[[], T_Result]) -> T_Result:
        if self is UserFiltersTlsUsername.NONE:
            return none()
        if self is UserFiltersTlsUsername.COMMON_NAME:
            return common_name()
