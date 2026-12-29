

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ParticipantTransfersTransferTransferType(enum.StrEnum):
    """
    The type of transfer between schools
    """

    NEW_SCHOOL = "new_school"
    NEW_PROVIDER = "new_provider"
    UNKNOWN = "unknown"

    def visit(
        self,
        new_school: typing.Callable[[], T_Result],
        new_provider: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ParticipantTransfersTransferTransferType.NEW_SCHOOL:
            return new_school()
        if self is ParticipantTransfersTransferTransferType.NEW_PROVIDER:
            return new_provider()
        if self is ParticipantTransfersTransferTransferType.UNKNOWN:
            return unknown()
