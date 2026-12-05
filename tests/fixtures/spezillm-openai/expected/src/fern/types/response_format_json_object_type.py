

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResponseFormatJsonObjectType(enum.StrEnum):
    """
    The type of response format being defined: `json_object`
    """

    JSON_OBJECT = "json_object"

    def visit(self, json_object: typing.Callable[[], T_Result]) -> T_Result:
        if self is ResponseFormatJsonObjectType.JSON_OBJECT:
            return json_object()
