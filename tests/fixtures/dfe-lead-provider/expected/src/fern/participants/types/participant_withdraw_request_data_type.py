

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ParticipantWithdrawRequestDataType(enum.StrEnum):
    PARTICIPANT_WITHDRAW = "participant-withdraw"

    def visit(self, participant_withdraw: typing.Callable[[], T_Result]) -> T_Result:
        if self is ParticipantWithdrawRequestDataType.PARTICIPANT_WITHDRAW:
            return participant_withdraw()
