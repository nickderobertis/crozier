

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IoSchemaDescriptorFormat(enum.StrEnum):
    JSON_SCHEMA = "json_schema"
    PROTOBUF = "protobuf"
    AVRO = "avro"

    def visit(
        self,
        json_schema: typing.Callable[[], T_Result],
        protobuf: typing.Callable[[], T_Result],
        avro: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IoSchemaDescriptorFormat.JSON_SCHEMA:
            return json_schema()
        if self is IoSchemaDescriptorFormat.PROTOBUF:
            return protobuf()
        if self is IoSchemaDescriptorFormat.AVRO:
            return avro()
