

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SettingTypesResponseInnerTypeName(enum.StrEnum):
    """
    The type of the setting name.
    """

    BOOLEAN = "boolean"
    INTEGER = "integer"

    def visit(self, boolean: typing.Callable[[], T_Result], integer: typing.Callable[[], T_Result]) -> T_Result:
        if self is SettingTypesResponseInnerTypeName.BOOLEAN:
            return boolean()
        if self is SettingTypesResponseInnerTypeName.INTEGER:
            return integer()
