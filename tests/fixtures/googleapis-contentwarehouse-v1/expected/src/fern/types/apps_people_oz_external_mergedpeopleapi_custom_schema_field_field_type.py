

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiCustomSchemaFieldFieldType(enum.StrEnum):
    CUSTOM_FIELD_TYPE_UNKNOWN = "CUSTOM_FIELD_TYPE_UNKNOWN"
    STRING = "STRING"
    INT64 = "INT64"
    BOOL = "BOOL"
    DOUBLE = "DOUBLE"
    EMAIL = "EMAIL"
    PHONE = "PHONE"
    DATE = "DATE"

    def visit(
        self,
        custom_field_type_unknown: typing.Callable[[], T_Result],
        string: typing.Callable[[], T_Result],
        int64: typing.Callable[[], T_Result],
        bool_: typing.Callable[[], T_Result],
        double: typing.Callable[[], T_Result],
        email: typing.Callable[[], T_Result],
        phone: typing.Callable[[], T_Result],
        date: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiCustomSchemaFieldFieldType.CUSTOM_FIELD_TYPE_UNKNOWN:
            return custom_field_type_unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiCustomSchemaFieldFieldType.STRING:
            return string()
        if self is AppsPeopleOzExternalMergedpeopleapiCustomSchemaFieldFieldType.INT64:
            return int64()
        if self is AppsPeopleOzExternalMergedpeopleapiCustomSchemaFieldFieldType.BOOL:
            return bool_()
        if self is AppsPeopleOzExternalMergedpeopleapiCustomSchemaFieldFieldType.DOUBLE:
            return double()
        if self is AppsPeopleOzExternalMergedpeopleapiCustomSchemaFieldFieldType.EMAIL:
            return email()
        if self is AppsPeopleOzExternalMergedpeopleapiCustomSchemaFieldFieldType.PHONE:
            return phone()
        if self is AppsPeopleOzExternalMergedpeopleapiCustomSchemaFieldFieldType.DATE:
            return date()
