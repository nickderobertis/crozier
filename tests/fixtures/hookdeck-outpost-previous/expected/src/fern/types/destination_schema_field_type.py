

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DestinationSchemaFieldType(enum.StrEnum):
    TEXT = "text"
    CHECKBOX = "checkbox"
    KEY_VALUE_MAP = "key_value_map"
    SELECT = "select"

    def visit(
        self,
        text: typing.Callable[[], T_Result],
        checkbox: typing.Callable[[], T_Result],
        key_value_map: typing.Callable[[], T_Result],
        select: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DestinationSchemaFieldType.TEXT:
            return text()
        if self is DestinationSchemaFieldType.CHECKBOX:
            return checkbox()
        if self is DestinationSchemaFieldType.KEY_VALUE_MAP:
            return key_value_map()
        if self is DestinationSchemaFieldType.SELECT:
            return select()
