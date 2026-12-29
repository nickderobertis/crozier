

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeclarationPre2025CompletedAttributesDeclarationType(enum.StrEnum):
    """
    The event declaration type
    """

    COMPLETED = "completed"

    def visit(self, completed: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeclarationPre2025CompletedAttributesDeclarationType.COMPLETED:
            return completed()
