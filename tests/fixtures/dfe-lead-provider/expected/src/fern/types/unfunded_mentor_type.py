

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UnfundedMentorType(enum.StrEnum):
    """
    The data type.
    """

    UNFUNDED_MENTOR = "unfunded-mentor"

    def visit(self, unfunded_mentor: typing.Callable[[], T_Result]) -> T_Result:
        if self is UnfundedMentorType.UNFUNDED_MENTOR:
            return unfunded_mentor()
