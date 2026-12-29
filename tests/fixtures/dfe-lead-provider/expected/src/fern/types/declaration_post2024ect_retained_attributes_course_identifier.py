

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeclarationPost2024EctRetainedAttributesCourseIdentifier(enum.StrEnum):
    """
    The type of course the participant is enrolled in
    """

    ECF_INDUCTION = "ecf-induction"

    def visit(self, ecf_induction: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeclarationPost2024EctRetainedAttributesCourseIdentifier.ECF_INDUCTION:
            return ecf_induction()
