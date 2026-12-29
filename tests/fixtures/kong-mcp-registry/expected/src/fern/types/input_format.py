

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InputFormat(enum.StrEnum):
    """
    Specifies the input format. Supported values include `filepath`, which should be interpreted as a file on the user's filesystem.

    When the input is converted to a string, booleans should be represented by the strings "true" and "false", and numbers should be represented as decimal values.
    """

    STRING = "string"
    NUMBER = "number"
    BOOLEAN = "boolean"
    FILEPATH = "filepath"

    def visit(
        self,
        string: typing.Callable[[], T_Result],
        number: typing.Callable[[], T_Result],
        boolean: typing.Callable[[], T_Result],
        filepath: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InputFormat.STRING:
            return string()
        if self is InputFormat.NUMBER:
            return number()
        if self is InputFormat.BOOLEAN:
            return boolean()
        if self is InputFormat.FILEPATH:
            return filepath()
