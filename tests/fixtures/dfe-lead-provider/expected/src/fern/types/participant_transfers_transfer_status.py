

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ParticipantTransfersTransferStatus(enum.StrEnum):
    """
    The status of the transfer, if both leaving and joining SIT have completed their journeys or only one has
    """

    INCOMPLETE = "incomplete"
    COMPLETE = "complete"

    def visit(self, incomplete: typing.Callable[[], T_Result], complete: typing.Callable[[], T_Result]) -> T_Result:
        if self is ParticipantTransfersTransferStatus.INCOMPLETE:
            return incomplete()
        if self is ParticipantTransfersTransferStatus.COMPLETE:
            return complete()
