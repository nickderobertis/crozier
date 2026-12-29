

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ParticipantTransferType(enum.StrEnum):
    """
    The data type.
    """

    PARTICIPANT_TRANSFER = "participant-transfer"

    def visit(self, participant_transfer: typing.Callable[[], T_Result]) -> T_Result:
        if self is ParticipantTransferType.PARTICIPANT_TRANSFER:
            return participant_transfer()
