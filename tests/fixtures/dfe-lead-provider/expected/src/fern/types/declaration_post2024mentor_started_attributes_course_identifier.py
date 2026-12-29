

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeclarationPost2024MentorStartedAttributesCourseIdentifier(enum.StrEnum):
    """
    The type of course the participant is enrolled in
    """

    ECF_MENTOR = "ecf-mentor"

    def visit(self, ecf_mentor: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeclarationPost2024MentorStartedAttributesCourseIdentifier.ECF_MENTOR:
            return ecf_mentor()
