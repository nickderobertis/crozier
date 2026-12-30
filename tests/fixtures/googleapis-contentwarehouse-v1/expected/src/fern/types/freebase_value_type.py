

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FreebaseValueType(enum.StrEnum):
    TYPE_NULL = "TYPE_NULL"
    TYPE_ID = "TYPE_ID"
    TYPE_TEXT = "TYPE_TEXT"
    TYPE_ENUM = "TYPE_ENUM"
    TYPE_KEY = "TYPE_KEY"
    TYPE_URI = "TYPE_URI"
    TYPE_DATETIME = "TYPE_DATETIME"
    TYPE_BOOL = "TYPE_BOOL"
    TYPE_INT = "TYPE_INT"
    TYPE_FLOAT = "TYPE_FLOAT"
    TYPE_COMPOUND = "TYPE_COMPOUND"
    TYPE_PROTO = "TYPE_PROTO"
    TYPE_EXTENSION = "TYPE_EXTENSION"
    TYPE_NESTED_STRUCT = "TYPE_NESTED_STRUCT"
    TYPE_SEMANTIC_REFERENCE = "TYPE_SEMANTIC_REFERENCE"
    TYPE_LAT_LONG = "TYPE_LAT_LONG"
    TYPE_MEASUREMENT = "TYPE_MEASUREMENT"
    TYPE_HAS_VALUE = "TYPE_HAS_VALUE"
    TYPE_HAS_NO_VALUE = "TYPE_HAS_NO_VALUE"

    def visit(
        self,
        type_null: typing.Callable[[], T_Result],
        type_id: typing.Callable[[], T_Result],
        type_text: typing.Callable[[], T_Result],
        type_enum: typing.Callable[[], T_Result],
        type_key: typing.Callable[[], T_Result],
        type_uri: typing.Callable[[], T_Result],
        type_datetime: typing.Callable[[], T_Result],
        type_bool: typing.Callable[[], T_Result],
        type_int: typing.Callable[[], T_Result],
        type_float: typing.Callable[[], T_Result],
        type_compound: typing.Callable[[], T_Result],
        type_proto: typing.Callable[[], T_Result],
        type_extension: typing.Callable[[], T_Result],
        type_nested_struct: typing.Callable[[], T_Result],
        type_semantic_reference: typing.Callable[[], T_Result],
        type_lat_long: typing.Callable[[], T_Result],
        type_measurement: typing.Callable[[], T_Result],
        type_has_value: typing.Callable[[], T_Result],
        type_has_no_value: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FreebaseValueType.TYPE_NULL:
            return type_null()
        if self is FreebaseValueType.TYPE_ID:
            return type_id()
        if self is FreebaseValueType.TYPE_TEXT:
            return type_text()
        if self is FreebaseValueType.TYPE_ENUM:
            return type_enum()
        if self is FreebaseValueType.TYPE_KEY:
            return type_key()
        if self is FreebaseValueType.TYPE_URI:
            return type_uri()
        if self is FreebaseValueType.TYPE_DATETIME:
            return type_datetime()
        if self is FreebaseValueType.TYPE_BOOL:
            return type_bool()
        if self is FreebaseValueType.TYPE_INT:
            return type_int()
        if self is FreebaseValueType.TYPE_FLOAT:
            return type_float()
        if self is FreebaseValueType.TYPE_COMPOUND:
            return type_compound()
        if self is FreebaseValueType.TYPE_PROTO:
            return type_proto()
        if self is FreebaseValueType.TYPE_EXTENSION:
            return type_extension()
        if self is FreebaseValueType.TYPE_NESTED_STRUCT:
            return type_nested_struct()
        if self is FreebaseValueType.TYPE_SEMANTIC_REFERENCE:
            return type_semantic_reference()
        if self is FreebaseValueType.TYPE_LAT_LONG:
            return type_lat_long()
        if self is FreebaseValueType.TYPE_MEASUREMENT:
            return type_measurement()
        if self is FreebaseValueType.TYPE_HAS_VALUE:
            return type_has_value()
        if self is FreebaseValueType.TYPE_HAS_NO_VALUE:
            return type_has_no_value()
