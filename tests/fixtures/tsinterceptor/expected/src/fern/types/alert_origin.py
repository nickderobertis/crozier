

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AlertOrigin(enum.StrEnum):
    """
    Origin of the message that triggered this alert
    """

    CLIENT = "client"
    SERVER = "server"

    def visit(self, client: typing.Callable[[], T_Result], server: typing.Callable[[], T_Result]) -> T_Result:
        if self is AlertOrigin.CLIENT:
            return client()
        if self is AlertOrigin.SERVER:
            return server()
