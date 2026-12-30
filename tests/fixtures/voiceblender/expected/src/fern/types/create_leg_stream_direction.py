

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CreateLegStreamDirection(enum.StrEnum):
    """
    Media direction for this stream, from this server's point of view. Defaults to sendrecv.
    """

    SENDRECV = "sendrecv"
    SENDONLY = "sendonly"
    RECVONLY = "recvonly"
    INACTIVE = "inactive"

    def visit(
        self,
        sendrecv: typing.Callable[[], T_Result],
        sendonly: typing.Callable[[], T_Result],
        recvonly: typing.Callable[[], T_Result],
        inactive: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateLegStreamDirection.SENDRECV:
            return sendrecv()
        if self is CreateLegStreamDirection.SENDONLY:
            return sendonly()
        if self is CreateLegStreamDirection.RECVONLY:
            return recvonly()
        if self is CreateLegStreamDirection.INACTIVE:
            return inactive()
