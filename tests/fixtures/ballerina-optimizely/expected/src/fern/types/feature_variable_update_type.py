

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FeatureVariableUpdateType(enum.StrEnum):
    """
    The datatype for this Feature Variable
    """

    BOOLEAN = "boolean"
    STRING = "string"
    DOUBLE = "double"
    INTEGER = "integer"
    JSON = "json"

    def visit(
        self,
        boolean: typing.Callable[[], T_Result],
        string: typing.Callable[[], T_Result],
        double: typing.Callable[[], T_Result],
        integer: typing.Callable[[], T_Result],
        json: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FeatureVariableUpdateType.BOOLEAN:
            return boolean()
        if self is FeatureVariableUpdateType.STRING:
            return string()
        if self is FeatureVariableUpdateType.DOUBLE:
            return double()
        if self is FeatureVariableUpdateType.INTEGER:
            return integer()
        if self is FeatureVariableUpdateType.JSON:
            return json()
