

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventConfigBaseEventOrigin(enum.StrEnum):
    """
    Definition ownership. Built-ins always win a name collision.
    """

    BUILTIN = "builtin"
    CUSTOM = "custom"

    def visit(self, builtin: typing.Callable[[], T_Result], custom: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventConfigBaseEventOrigin.BUILTIN:
            return builtin()
        if self is EventConfigBaseEventOrigin.CUSTOM:
            return custom()
