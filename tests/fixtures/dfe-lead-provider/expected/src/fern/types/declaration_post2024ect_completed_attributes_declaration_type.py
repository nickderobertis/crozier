

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeclarationPost2024EctCompletedAttributesDeclarationType(enum.StrEnum):
    """
    The event declaration type
    """

    COMPLETED = "completed"

    def visit(self, completed: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeclarationPost2024EctCompletedAttributesDeclarationType.COMPLETED:
            return completed()
