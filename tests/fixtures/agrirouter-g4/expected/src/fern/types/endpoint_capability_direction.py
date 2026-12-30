

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EndpointCapabilityDirection(enum.StrEnum):
    SEND = "SEND"
    RECEIVE = "RECEIVE"
    SEND_RECEIVE = "SEND_RECEIVE"

    def visit(
        self,
        send: typing.Callable[[], T_Result],
        receive: typing.Callable[[], T_Result],
        send_receive: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EndpointCapabilityDirection.SEND:
            return send()
        if self is EndpointCapabilityDirection.RECEIVE:
            return receive()
        if self is EndpointCapabilityDirection.SEND_RECEIVE:
            return send_receive()
