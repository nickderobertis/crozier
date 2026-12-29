

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ParticipantType(enum.StrEnum):
    """
    The data type.
    """

    PARTICIPANT = "participant"

    def visit(self, participant: typing.Callable[[], T_Result]) -> T_Result:
        if self is ParticipantType.PARTICIPANT:
            return participant()
