

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LegStreamViewDirection(enum.StrEnum):
    """
    Negotiated media direction from this server's point of view.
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
        if self is LegStreamViewDirection.SENDRECV:
            return sendrecv()
        if self is LegStreamViewDirection.SENDONLY:
            return sendonly()
        if self is LegStreamViewDirection.RECVONLY:
            return recvonly()
        if self is LegStreamViewDirection.INACTIVE:
            return inactive()
