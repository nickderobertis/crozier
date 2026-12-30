

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeclarationPre2025CompletedAttributesCourseIdentifier(enum.StrEnum):
    """
    The type of course the participant is enrolled in
    """

    ECF_INDUCTION = "ecf-induction"
    ECF_MENTOR = "ecf-mentor"

    def visit(
        self, ecf_induction: typing.Callable[[], T_Result], ecf_mentor: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is DeclarationPre2025CompletedAttributesCourseIdentifier.ECF_INDUCTION:
            return ecf_induction()
        if self is DeclarationPre2025CompletedAttributesCourseIdentifier.ECF_MENTOR:
            return ecf_mentor()
