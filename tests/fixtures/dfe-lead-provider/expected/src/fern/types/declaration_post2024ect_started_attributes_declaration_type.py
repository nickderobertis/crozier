

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeclarationPost2024EctStartedAttributesDeclarationType(enum.StrEnum):
    """
    The event declaration type
    """

    STARTED = "started"

    def visit(self, started: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeclarationPost2024EctStartedAttributesDeclarationType.STARTED:
            return started()
