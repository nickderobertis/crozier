

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeclarationPost2024MentorCompletedAttributesCourseIdentifier(enum.StrEnum):
    """
    The type of course the participant is enrolled in
    """

    ECF_MENTOR = "ecf-mentor"

    def visit(self, ecf_mentor: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeclarationPost2024MentorCompletedAttributesCourseIdentifier.ECF_MENTOR:
            return ecf_mentor()
