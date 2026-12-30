

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetMessagesRequestOrigin(enum.StrEnum):
    CLIENT = "client"
    SERVER = "server"

    def visit(self, client: typing.Callable[[], T_Result], server: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetMessagesRequestOrigin.CLIENT:
            return client()
        if self is GetMessagesRequestOrigin.SERVER:
            return server()
