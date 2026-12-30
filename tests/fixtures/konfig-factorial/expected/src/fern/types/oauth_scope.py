

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    READ = "read"
    """
    Required for all operations
    """

    WRITE = "write"
    """
    Required for write operations
    """

    def visit(self, read: typing.Callable[[], T_Result], write: typing.Callable[[], T_Result]) -> T_Result:
        if self is OauthScope.READ:
            return read()
        if self is OauthScope.WRITE:
            return write()
