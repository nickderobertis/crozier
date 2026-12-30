

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    WRITE_TOPOLOGY = "write:topology"
    """
    modify topology in your account
    """

    READ_TOPOLOGY = "read:topology"
    """
    read your topology
    """

    def visit(
        self, write_topology: typing.Callable[[], T_Result], read_topology: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is OauthScope.WRITE_TOPOLOGY:
            return write_topology()
        if self is OauthScope.READ_TOPOLOGY:
            return read_topology()
