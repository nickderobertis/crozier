

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BridgeViewDirection(enum.StrEnum):
    """
    Audio flow relative to the room in the path: bidirectional, send, receive, or none.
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
        if self is BridgeViewDirection.BIDIRECTIONAL:
            return bidirectional()
        if self is BridgeViewDirection.SEND:
            return send()
        if self is BridgeViewDirection.RECEIVE:
            return receive()
        if self is BridgeViewDirection.NONE:
            return none()
