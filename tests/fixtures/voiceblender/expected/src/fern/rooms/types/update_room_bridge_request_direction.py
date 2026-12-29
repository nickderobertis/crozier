

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateRoomBridgeRequestDirection(enum.StrEnum):
    """
    New audio flow relative to the room in the path: bidirectional, send, receive, or none.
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
        if self is UpdateRoomBridgeRequestDirection.BIDIRECTIONAL:
            return bidirectional()
        if self is UpdateRoomBridgeRequestDirection.SEND:
            return send()
        if self is UpdateRoomBridgeRequestDirection.RECEIVE:
            return receive()
        if self is UpdateRoomBridgeRequestDirection.NONE:
            return none()
