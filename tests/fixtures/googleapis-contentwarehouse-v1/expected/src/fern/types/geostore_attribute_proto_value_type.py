

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreAttributeProtoValueType(enum.StrEnum):
    NONE = "NONE"
    STRING = "STRING"
    INTEGER = "INTEGER"
    DOUBLE = "DOUBLE"
    BOOLEAN = "BOOLEAN"
    PROTO_VALUE = "PROTO_VALUE"
    INT64 = "INT64"
    FLOAT = "FLOAT"
    DISPLAY_ONLY = "DISPLAY_ONLY"
    UINT32 = "UINT32"
    ENUM_ID = "ENUM_ID"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        string: typing.Callable[[], T_Result],
        integer: typing.Callable[[], T_Result],
        double: typing.Callable[[], T_Result],
        boolean: typing.Callable[[], T_Result],
        proto_value: typing.Callable[[], T_Result],
        int64: typing.Callable[[], T_Result],
        float_: typing.Callable[[], T_Result],
        display_only: typing.Callable[[], T_Result],
        uint32: typing.Callable[[], T_Result],
        enum_id: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreAttributeProtoValueType.NONE:
            return none()
        if self is GeostoreAttributeProtoValueType.STRING:
            return string()
        if self is GeostoreAttributeProtoValueType.INTEGER:
            return integer()
        if self is GeostoreAttributeProtoValueType.DOUBLE:
            return double()
        if self is GeostoreAttributeProtoValueType.BOOLEAN:
            return boolean()
        if self is GeostoreAttributeProtoValueType.PROTO_VALUE:
            return proto_value()
        if self is GeostoreAttributeProtoValueType.INT64:
            return int64()
        if self is GeostoreAttributeProtoValueType.FLOAT:
            return float_()
        if self is GeostoreAttributeProtoValueType.DISPLAY_ONLY:
            return display_only()
        if self is GeostoreAttributeProtoValueType.UINT32:
            return uint32()
        if self is GeostoreAttributeProtoValueType.ENUM_ID:
            return enum_id()
