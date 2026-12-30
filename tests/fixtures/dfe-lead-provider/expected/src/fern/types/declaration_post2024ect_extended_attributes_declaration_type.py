

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeclarationPost2024EctExtendedAttributesDeclarationType(enum.StrEnum):
    """
    The event declaration type
    """

    EXTENDED1 = "extended-1"
    EXTENDED2 = "extended-2"
    EXTENDED3 = "extended-3"

    def visit(
        self,
        extended1: typing.Callable[[], T_Result],
        extended2: typing.Callable[[], T_Result],
        extended3: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeclarationPost2024EctExtendedAttributesDeclarationType.EXTENDED1:
            return extended1()
        if self is DeclarationPost2024EctExtendedAttributesDeclarationType.EXTENDED2:
            return extended2()
        if self is DeclarationPost2024EctExtendedAttributesDeclarationType.EXTENDED3:
            return extended3()
