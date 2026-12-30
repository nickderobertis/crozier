

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateRoomBridgeRequestDirection(enum.StrEnum):
    """
    Audio flow relative to the room in the path: bidirectional (both hear each other), send (path room → other only), receive (other → path room only), none (allocated but silent). Default: bidirectional.
    """

    BIDIRECTIONAL = "bidirectional"
    SEND = "send"
    RECEIVE = "receive"
    NONE = "none"

    def visit(
        self,
        bidirectional: typing.Callable[[], T_Result],
        send: typing.Callable[[], T_Result],
        receive: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateRoomBridgeRequestDirection.BIDIRECTIONAL:
            return bidirectional()
        if self is CreateRoomBridgeRequestDirection.SEND:
            return send()
        if self is CreateRoomBridgeRequestDirection.RECEIVE:
            return receive()
        if self is CreateRoomBridgeRequestDirection.NONE:
            return none()
