

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftEntityProfileAttributeValueType(enum.StrEnum):
    """
    The type of the value.
    """

    ATTRIBUTE_TYPE_STRING = "ATTRIBUTE_TYPE_STRING"
    ATTRIBUTE_TYPE_INT = "ATTRIBUTE_TYPE_INT"
    ATTRIBUTE_TYPE_FLOAT = "ATTRIBUTE_TYPE_FLOAT"
    ATTRIBUTE_TYPE_BOOL = "ATTRIBUTE_TYPE_BOOL"
    ATTRIBUTE_TYPE_DATETIME = "ATTRIBUTE_TYPE_DATETIME"

    def visit(
        self,
        attribute_type_string: typing.Callable[[], T_Result],
        attribute_type_int: typing.Callable[[], T_Result],
        attribute_type_float: typing.Callable[[], T_Result],
        attribute_type_bool: typing.Callable[[], T_Result],
        attribute_type_datetime: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSaftEntityProfileAttributeValueType.ATTRIBUTE_TYPE_STRING:
            return attribute_type_string()
        if self is NlpSaftEntityProfileAttributeValueType.ATTRIBUTE_TYPE_INT:
            return attribute_type_int()
        if self is NlpSaftEntityProfileAttributeValueType.ATTRIBUTE_TYPE_FLOAT:
            return attribute_type_float()
        if self is NlpSaftEntityProfileAttributeValueType.ATTRIBUTE_TYPE_BOOL:
            return attribute_type_bool()
        if self is NlpSaftEntityProfileAttributeValueType.ATTRIBUTE_TYPE_DATETIME:
            return attribute_type_datetime()
