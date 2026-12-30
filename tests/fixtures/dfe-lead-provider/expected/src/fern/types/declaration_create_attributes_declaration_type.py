

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeclarationCreateAttributesDeclarationType(enum.StrEnum):
    """
    The event declaration type.
    """

    STARTED = "started"
    RETAINED1 = "retained-1"
    RETAINED2 = "retained-2"
    RETAINED3 = "retained-3"
    RETAINED4 = "retained-4"
    COMPLETED = "completed"
    EXTENDED1 = "extended-1"
    EXTENDED2 = "extended-2"
    EXTENDED3 = "extended-3"

    def visit(
        self,
        started: typing.Callable[[], T_Result],
        retained1: typing.Callable[[], T_Result],
        retained2: typing.Callable[[], T_Result],
        retained3: typing.Callable[[], T_Result],
        retained4: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        extended1: typing.Callable[[], T_Result],
        extended2: typing.Callable[[], T_Result],
        extended3: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeclarationCreateAttributesDeclarationType.STARTED:
            return started()
        if self is DeclarationCreateAttributesDeclarationType.RETAINED1:
            return retained1()
        if self is DeclarationCreateAttributesDeclarationType.RETAINED2:
            return retained2()
        if self is DeclarationCreateAttributesDeclarationType.RETAINED3:
            return retained3()
        if self is DeclarationCreateAttributesDeclarationType.RETAINED4:
            return retained4()
        if self is DeclarationCreateAttributesDeclarationType.COMPLETED:
            return completed()
        if self is DeclarationCreateAttributesDeclarationType.EXTENDED1:
            return extended1()
        if self is DeclarationCreateAttributesDeclarationType.EXTENDED2:
            return extended2()
        if self is DeclarationCreateAttributesDeclarationType.EXTENDED3:
            return extended3()
