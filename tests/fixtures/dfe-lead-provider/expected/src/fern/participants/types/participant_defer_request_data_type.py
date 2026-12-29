

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ParticipantDeferRequestDataType(enum.StrEnum):
    PARTICIPANT_DEFER = "participant-defer"

    def visit(self, participant_defer: typing.Callable[[], T_Result]) -> T_Result:
        if self is ParticipantDeferRequestDataType.PARTICIPANT_DEFER:
            return participant_defer()
