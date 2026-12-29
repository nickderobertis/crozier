

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SettingTypesResponseInnerTypeDescription(enum.StrEnum):
    """
    The type of the setting description.
    """

    BOOLEAN = "boolean"
    INTEGER = "integer"

    def visit(self, boolean: typing.Callable[[], T_Result], integer: typing.Callable[[], T_Result]) -> T_Result:
        if self is SettingTypesResponseInnerTypeDescription.BOOLEAN:
            return boolean()
        if self is SettingTypesResponseInnerTypeDescription.INTEGER:
            return integer()
