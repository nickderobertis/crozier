

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NatsUserRulePayloadAllowedConnectionTypesItem(enum.StrEnum):
    STANDARD = "STANDARD"
    WEBSOCKET = "WEBSOCKET"
    LEAFNODE = "LEAFNODE"
    LEAFNODE_WS = "LEAFNODE_WS"
    MQTT = "MQTT"
    MQTT_WS = "MQTT_WS"
    IN_PROCESS = "IN_PROCESS"

    def visit(
        self,
        standard: typing.Callable[[], T_Result],
        websocket: typing.Callable[[], T_Result],
        leafnode: typing.Callable[[], T_Result],
        leafnode_ws: typing.Callable[[], T_Result],
        mqtt: typing.Callable[[], T_Result],
        mqtt_ws: typing.Callable[[], T_Result],
        in_process: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NatsUserRulePayloadAllowedConnectionTypesItem.STANDARD:
            return standard()
        if self is NatsUserRulePayloadAllowedConnectionTypesItem.WEBSOCKET:
            return websocket()
        if self is NatsUserRulePayloadAllowedConnectionTypesItem.LEAFNODE:
            return leafnode()
        if self is NatsUserRulePayloadAllowedConnectionTypesItem.LEAFNODE_WS:
            return leafnode_ws()
        if self is NatsUserRulePayloadAllowedConnectionTypesItem.MQTT:
            return mqtt()
        if self is NatsUserRulePayloadAllowedConnectionTypesItem.MQTT_WS:
            return mqtt_ws()
        if self is NatsUserRulePayloadAllowedConnectionTypesItem.IN_PROCESS:
            return in_process()
