

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeclarationPost2024EctRetainedAttributesDeclarationType(enum.StrEnum):
    """
    The event declaration type
    """

    RETAINED1 = "retained-1"
    RETAINED2 = "retained-2"
    RETAINED3 = "retained-3"
    RETAINED4 = "retained-4"

    def visit(
        self,
        retained1: typing.Callable[[], T_Result],
        retained2: typing.Callable[[], T_Result],
        retained3: typing.Callable[[], T_Result],
        retained4: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeclarationPost2024EctRetainedAttributesDeclarationType.RETAINED1:
            return retained1()
        if self is DeclarationPost2024EctRetainedAttributesDeclarationType.RETAINED2:
            return retained2()
        if self is DeclarationPost2024EctRetainedAttributesDeclarationType.RETAINED3:
            return retained3()
        if self is DeclarationPost2024EctRetainedAttributesDeclarationType.RETAINED4:
            return retained4()
