

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2MqttStatusResponseState(enum.StrEnum):
    INIT = "init"
    READY = "ready"
    DISCONNECTED = "disconnected"
    LOST = "lost"
    ALERT = "alert"

    def visit(
        self,
        init: typing.Callable[[], T_Result],
        ready: typing.Callable[[], T_Result],
        disconnected: typing.Callable[[], T_Result],
        lost: typing.Callable[[], T_Result],
        alert: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiV2MqttStatusResponseState.INIT:
            return init()
        if self is GetApiV2MqttStatusResponseState.READY:
            return ready()
        if self is GetApiV2MqttStatusResponseState.DISCONNECTED:
            return disconnected()
        if self is GetApiV2MqttStatusResponseState.LOST:
            return lost()
        if self is GetApiV2MqttStatusResponseState.ALERT:
            return alert()
