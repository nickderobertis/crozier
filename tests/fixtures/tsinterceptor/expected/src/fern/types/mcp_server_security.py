

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class McpServerSecurity(enum.StrEnum):
    """
    Security type for the server
    """

    NETWORK = "network"
    CONTAINER = "container"
    WRAPPED = "wrapped"
    UNMANAGED = "unmanaged"

    def visit(
        self,
        network: typing.Callable[[], T_Result],
        container: typing.Callable[[], T_Result],
        wrapped: typing.Callable[[], T_Result],
        unmanaged: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is McpServerSecurity.NETWORK:
            return network()
        if self is McpServerSecurity.CONTAINER:
            return container()
        if self is McpServerSecurity.WRAPPED:
            return wrapped()
        if self is McpServerSecurity.UNMANAGED:
            return unmanaged()
