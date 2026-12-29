

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AiGatewayProviderSettingType(enum.StrEnum):
    BOOLEAN = "boolean"
    FLOAT = "float"
    INTEGER = "integer"
    MAP = "map"
    SELECT = "select"
    STRING = "string"

    def visit(
        self,
        boolean: typing.Callable[[], T_Result],
        float_: typing.Callable[[], T_Result],
        integer: typing.Callable[[], T_Result],
        map_: typing.Callable[[], T_Result],
        select: typing.Callable[[], T_Result],
        string: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AiGatewayProviderSettingType.BOOLEAN:
            return boolean()
        if self is AiGatewayProviderSettingType.FLOAT:
            return float_()
        if self is AiGatewayProviderSettingType.INTEGER:
            return integer()
        if self is AiGatewayProviderSettingType.MAP:
            return map_()
        if self is AiGatewayProviderSettingType.SELECT:
            return select()
        if self is AiGatewayProviderSettingType.STRING:
            return string()
