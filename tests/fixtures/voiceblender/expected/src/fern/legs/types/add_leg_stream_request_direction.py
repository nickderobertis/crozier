

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AddLegStreamRequestDirection(enum.StrEnum):
    """
    Media direction for the new stream, from this server's point of view. Defaults to sendrecv.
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
        if self is AddLegStreamRequestDirection.SENDRECV:
            return sendrecv()
        if self is AddLegStreamRequestDirection.SENDONLY:
            return sendonly()
        if self is AddLegStreamRequestDirection.RECVONLY:
            return recvonly()
        if self is AddLegStreamRequestDirection.INACTIVE:
            return inactive()
